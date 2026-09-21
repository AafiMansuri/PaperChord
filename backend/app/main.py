import os
import glob
import torch
from transformers import T5Tokenizer, T5ForConditionalGeneration
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

from paperchord_core.chord_vocab import MODE_TOKENS
from paperchord_core.midi_render import render
from paperchord_core.transpose import chord_name, realize_progression
from paperchord_core.types import Mode

app = FastAPI()

MODEL_DIR = os.path.join("model", "t5-chord-generator")
MIDI_DIR = "generated_midi"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

NOTE_NAME_TO_PC = {
    "C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5,
    "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11,
}

os.makedirs(MIDI_DIR, exist_ok=True)
print(f"Loading model on {DEVICE}...")

try:
    tokenizer = T5Tokenizer.from_pretrained(MODEL_DIR)
    model = T5ForConditionalGeneration.from_pretrained(MODEL_DIR)
    model.to(DEVICE)
    model.eval()
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class GenerationRequest(BaseModel):
    prompt: str
    key_root: str
    key_type: str
    style: str = "block"
    bpm: int = 120


def cleanup_old_midi_files():
    """Delete all existing MIDI files in the generated_midi folder."""
    pattern = os.path.join(MIDI_DIR, "*.mid")
    midi_files = glob.glob(pattern)
    for file_path in midi_files:
        try:
            os.remove(file_path)
        except Exception as e:
            print(f"Warning: Could not delete {file_path}: {e}")

@app.get("/api/health")
def health_check():
    """A simple endpoint to check if the server is running."""
    return {"status": "ok", "model_loaded": model is not None}

@app.post("/api/generate")
async def generate_progression(req: GenerationRequest):
    """
    The main API endpoint.
    Takes a prompt and key, returns chords and a MIDI filename.
    """
    if model is None:
        raise HTTPException(status_code=500, detail="Model is not loaded")

    try:
        cleanup_old_midi_files()

        input_text = f"generate chord progression: {req.key_type} key {req.prompt}"

        input_ids = tokenizer(
            input_text, return_tensors="pt", max_length=64, truncation=True
        ).input_ids.to(DEVICE)

        with torch.no_grad():
            output_ids = model.generate(
                input_ids,
                max_length=24,
                min_length=4,
                do_sample=True,
                temperature=0.9,
                top_k=50,
                top_p=0.95,
                num_return_sequences=10,
            )

        variations = []

        for i, seq_ids in enumerate(output_ids):
            if len(variations) >= 3:
                break

            try:
                roman_progression = tokenizer.decode(seq_ids, skip_special_tokens=True)
                roman_list = roman_progression.split()

                # Strip a leading mode token if the model emitted one.
                if roman_list and roman_list[0] in MODE_TOKENS:
                    mode = Mode.MAJOR if roman_list[0] == MODE_TOKENS[0] else Mode.MINOR
                    roman_list = roman_list[1:]
                else:
                    mode = Mode.MAJOR if req.key_type == "major" else Mode.MINOR

                if len(roman_list) != 4:
                    continue

                key_root_pc = NOTE_NAME_TO_PC[req.key_root]
                chords = realize_progression(roman_list, key_root_pc, mode)
                chord_names = [chord_name(c, key_root_pc, mode) for c in chords]

                output_filename = f"gen_{len(variations)}_{os.urandom(4).hex()}.mid"
                midi_path = os.path.join(MIDI_DIR, output_filename)
                render(chords, midi_path, style=req.style, bpm=req.bpm)

                variations.append({
                    "id": len(variations),
                    "roman": " ".join(roman_list),
                    "chords": chord_names,
                    "midi_filename": output_filename,
                    "style": req.style
                })

            except Exception as e:
                print(f"⚠️ Variation candidate failed: {e}")
                continue

        if not variations:
            raise HTTPException(status_code=500, detail="Could not generate valid 4-chord progressions. Please try again.")

        return {"variations": variations}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/download/{filename}")
async def download_midi(filename: str):
    """Download endpoint for generated MIDI files."""
    if ".." in filename or not filename.endswith(".mid"):
        raise HTTPException(status_code=400, detail="Invalid filename")

    file_path = os.path.join(MIDI_DIR, filename)

    if os.path.exists(file_path):
        return FileResponse(file_path, media_type="audio/midi", filename=filename)

    raise HTTPException(status_code=404, detail="File not found")
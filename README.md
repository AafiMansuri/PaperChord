# PaperChord

An AI-powered chord progression generator that uses fine-tuned T5-small to generate Roman numeral chord progressions based on user descriptions of mood, genre, or vibe. The generated progressions are then converted to MIDI files with multiple style variations.

## Project Overview

PaperChord is a full-stack application that combines NLP and music theory:

1. **Theory engine (`paperchord_core`)**: Chord vocabulary, transposition, note spelling, voicing, and MIDI writing — shared by the backend and the training scripts
2. **Backend (FastAPI)**: Hosts the fine-tuned T5 model and provides REST API endpoints
3. **Frontend (Next.js)**: Web interface for generating and previewing progressions
4. **Training Pipeline**: Scripts for synthetic data generation and model fine-tuning

### Workflow

1. User provides a text description (e.g., "dark moody trap progression")
2. T5 model generates a key-agnostic Roman numeral progression (e.g., `i7 iv7 VImaj7 v7`)
3. Theory engine transposes it into the requested key and spells the chords
4. Voicing picks an octave placement so adjacent chords stay close together
5. MIDI generator renders 3 variations in the chosen playing style
6. User previews them in the browser and downloads the MIDI

Steps 2 and 3 are deliberately separate: the model learns harmonic *function*
while the engine guarantees musical correctness. The model never emits a wrong
note, because it never emits notes at all — only degrees and qualities.

## Screenshots

### Landing Page
![Landing Page - Welcome message and prompt input](./screenshots/landing-page.png)
*The main interface where users can describe their desired chord progression mood, select key and scale, and choose a playing style.*

### Generated Results
![Generated Output](./screenshots/generated-results.png)
*Three variations of chord progressions with Roman numeral notation, chord names, and interactive MIDI preview players.*

## Project Structure

```
PaperChord/
├── paperchord_core/  # Shared music theory engine (chord vocabulary,
│                     #   transposition, note spelling, voicing, MIDI)
├── backend/          # FastAPI server with the fine-tuned model
├── frontend/         # Next.js web application
├── training/         # Data generation, fine-tuning, evaluation
├── scripts/          # Utilities (audition.py renders sample MIDI)
└── tests/            # Tests for paperchord_core
```

`paperchord_core` is imported by both the backend and the training scripts, so
chord symbols mean exactly the same thing during data generation and at
inference time. It is installed with `pip install -e .` from the repo root.

## Setup

### Prerequisites

- Python 3.8+
- Node.js 18+
- CUDA-capable GPU (for training, optional for inference)

### Backend Setup

```bash
# 1. Install the shared theory engine (from the repo root, not backend/)
#    Both the backend and the training scripts import this.
pip install -e .

# 2. Install the backend's own dependencies
cd backend
pip install -r requirements.txt

# The model should be in backend/model/t5-chord-generator/
# If not, download it or train it (see Model Setup below)

# 3. Run the server -- must be from backend/, the model path is relative
uvicorn app.main:app --reload --port 8000
```

Step 1 is required. `paperchord_core` is a local package declared in the root
`pyproject.toml`; without the editable install the backend raises
`ModuleNotFoundError: No module named 'paperchord_core'`.

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at `http://localhost:3000`

### Model Setup

**Important**: The fine-tuned model is not included in this repository due to file size constraints (~231 MB). You have two options:

#### Option 1: Download Pre-trained Model (Recommended)

1. Download the model from [Google Drive](https://drive.google.com/file/d/17etwjLVpBrR591ykxzST8XOFnRBeMFoY/view?usp=sharing)
2. Extract the model files to `backend/model/t5-chord-generator/`
3. The directory should contain:
   - `config.json`
   - `tokenizer_config.json`
   - `special_tokens_map.json`
   - `spiece.model`
   - `generation_config.json`
   - `model.safetensors`

#### Option 2: Fine-tune Your Own Model

See the [Training Setup](#training-setup) section below for instructions on training the model from scratch.

### Training Setup

**Note**: Training requires a GPU with CUDA support. Training typically takes 30 minutes depending on your GPU.

```bash
# Install the shared theory engine first, from the repo root
pip install -e .

cd training
pip install -r requirements.txt

# Step 1: Generate the synthetic dataset from the genre patterns.
#         Writes to training/data_generation/datasets/v3/
python data_generation/generate_data_v3.py

# Step 2: Fine-tune T5-small
python train_model.py

# Step 3: Evaluate (optional)
python evaluate_model.py

# Step 4: Copy the trained model into the backend
# Windows PowerShell:
xcopy /E /I training\chord-models\t5-chord-generator backend\model\t5-chord-generator

# Linux/Mac:
cp -r training/chord-models/t5-chord-generator/* ../backend/model/t5-chord-generator/
```

**Note**: the training script saves the best model by validation loss. Copy the
final model directory, not the intermediate `checkpoint-*` folders.

**Known limitation**: dataset generation is not seeded, so each run produces a
different set of prompts and a different train/validation split. Two training
runs are therefore not directly comparable.

## API Endpoints

### `POST /api/generate`

Generate chord progressions from a text prompt.

**Request Body:**
```json
{
  "prompt": "dark moody trap progression",
  "key_root": "C",
  "key_type": "minor",
  "style": "block"
}
```

**Response:**
```json
{
  "variations": [
    {
      "id": 0,
      "roman": "i9 iv7 VImaj7 v7",
      "chords": ["Cm9", "Fm7", "Abmaj7", "Gm7"],
      "midi_filename": "gen_0_abc123.mid",
      "style": "block"
    }
  ]
}
```

### `GET /api/download/{filename}`

Download a generated MIDI file.

### `GET /api/health`

Health check endpoint.

## Features

- **Extended harmony**: 7ths, 9ths, 6ths, suspensions, and borrowed chords — not just triads
- **Correct note spelling**: Chord names follow the key signature (`C minor` gives `Eb`, not `D#`)
- **Multiple Styles**: Block chords, strum, pulse, and two rhythmic patterns
- **Voice leading**: Octave placement keeps adjacent chords close, anchored so no key starts in the wrong register
- **Key Transposition**: Any of the 12 roots, major or minor — verified across all 24 combinations
- **Genre-aware tempo**: MIDI files carry a tempo rather than defaulting to 120 BPM
- **Real-time Preview**: Play MIDI directly in the browser
- **Multiple Variations**: 3 different progressions per request

## Dataset Versions

The project includes multiple dataset versions showing the evolution of the data generation approach:

### v1 (Initial Version)
- **Files**: `training/data_generation/datasets/v1/`
- **Script**: `generate_data_v1.py`
- **Characteristics**: Basic prompt generation with simple templates, mood extraction from descriptions
- **Purpose**: Initial proof of concept with 50 variations per pattern

### v2 (Improved Version)
- **Files**: `training/data_generation/datasets/v2/`
- **Script**: `generate_data_v2.py`
- **Characteristics**: Enhanced prompt variety with 7 template types, better mood matching, improved grammatical structure
- **Purpose**: Improved data quality and prompt diversity

### v3 (Current Version)
- **Files**: `training/data_generation/datasets/v3/`
- **Script**: `generate_data_v3.py`
- **Characteristics**: Refined prompt templates, better genre-mood alignment, 100 prompts per pattern, cleaner data structure
- **Purpose**: Final dataset used for training the model

## Chord Vocabulary

Progressions are generated as key-agnostic Roman numerals, then transposed into
whatever key the user picks. The vocabulary covers **42 symbols** — 25 usable in
major, 23 in minor, six shared between them.

| Group | Major | Minor |
|---|---|---|
| Triads | `I ii iii IV V vi viidim` | `i iidim III iv v VI VII` |
| Sevenths | `Imaj7 ii7 IVmaj7 V7 vi7` | `i7 iim7b5 IIImaj7 iv7 v7 VImaj7 VII7` |
| Ninths | `Imaj9 IVmaj9 vi9 V9` | `i9 iv9 VImaj9` |
| Suspensions | `Isus4 Isus2 Vsus4` | `Isus4 Isus2 Vsus4` |
| Added / sixth | `Iadd9 IVadd9 I6` | `i6` |
| Non-diatonic | `iv bVI bVII` (borrowed) | `V V7` (harmonic minor) |

Two deliberate inclusions worth noting. `V` and `V7` in a minor key require the
raised seventh from harmonic minor — without them the `V7 → i` cadence, the most
common ending in minor-key music, is unreachable. And minor `iv`, `bVI`, `bVII`
in a major key are borrowed from the parallel minor; they carry much of the
emotional weight in pop and R&B.

The engine renders faithfully whatever symbol it is given; a per-mode whitelist
decides what may be given. That separation is what allows non-diatonic chords
without loosening correctness elsewhere.

Transposition is verified across all 24 key/mode combinations, and note spelling
follows the key signature — `C minor` renders `Eb`, not `D#`.

## Model Details

- **Base Model**: T5-small
- **Task**: Text-to-chord-progression generation
- **Input Format**: `"generate chord progression: {user prompt}"`
- **Output Format**: Space-separated Roman numerals, e.g. `i7 iv7 VImaj7 v7`.
  The backend also accepts an optional leading mode token (`<minor> i9 iv7 ...`)
  for a future retrained model; the current model does not emit one, so mode
  comes from the request's `key_type`.
- **Training Data**: Synthetic dataset built from genre-specific patterns (trap, pop, R&B)
- **Weights**: train them yourself with the scripts above (GPU recommended), or download the pre-trained model from the Google Drive link in Model Setup

## Technologies

- **Backend**: FastAPI, PyTorch, Transformers, mido
- **Frontend**: Next.js, React, TypeScript, Tone.js
- **ML**: Hugging Face Transformers, T5-small
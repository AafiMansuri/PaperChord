import json
import torch
import re
from tqdm import tqdm
import evaluate
from transformers import T5Tokenizer, T5ForConditionalGeneration
from typing import List, Dict, Any

MODEL_DIR = "t5-chord-generator-v3.1"
VAL_METADATA_FILE = "training\\data_generation\\datasets\\v3.1\\val_metadata.json"
RESULTS_FILE = "training\\evaluation_results_v3.1.json"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

VALID_ROMAN_TOKENS = {
    'I', 'ii', 'iii', 'IV', 'V', 'vi',
    'i', 'III', 'iv', 'v', 'VI', 'VII',
    'iidim', 'viidim'
}

MAJOR_CHORDS = {'I', 'ii', 'iii', 'IV', 'V', 'vi', 'viidim'}
MINOR_CHORDS = {'i', 'iidim', 'III', 'iv', 'v', 'VI', 'VII'}

def load_data(filepath: str) -> List[Dict[str, Any]]:
    """Loads the validation data with metadata."""
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def load_model_and_tokenizer(model_dir: str):
    """Loads the fine-tuned model and tokenizer from disk."""
    print(f"Loading model and tokenizer from {model_dir}...")
    tokenizer = T5Tokenizer.from_pretrained(model_dir)
    model = T5ForConditionalGeneration.from_pretrained(model_dir)
    model.to(DEVICE)
    model.eval()
    print(f"Model loaded successfully on {DEVICE}.")
    return model, tokenizer

def generate_predictions(
    model, 
    tokenizer, 
    val_data: List[Dict[str, Any]]
) -> List[Dict[str, Any]]:
    """Generates predictions for all prompts in the validation set."""
    print(f"Generating {len(val_data)} predictions...")
    results = []
    
    for item in tqdm(val_data):
        prompt = item["input_prompt"]
        ground_truth = item["output_progression"]
        metadata = item["metadata"]
        
        input_text = "generate chord progression: " + prompt

        input_ids = tokenizer(
            input_text,
            return_tensors="pt",
            max_length=64,
            truncation=True
        ).input_ids.to(DEVICE)

        with torch.no_grad():
            output_ids = model.generate(
                input_ids,
                max_length=16,
                num_beams=4,
                early_stopping=True
            )
        
        prediction = tokenizer.decode(
            output_ids[0], 
            skip_special_tokens=True
        )
        
        results.append({
            "prompt": prompt,
            "ground_truth": ground_truth,
            "prediction": prediction,
            "metadata": metadata
        })
        
    return results

def is_progression_valid(progression: str) -> bool:
    """Check if a generated progression is well-formed."""
    chords = progression.split()
    if len(chords) != 4:
        return False
    for chord in chords:
        if chord not in VALID_ROMAN_TOKENS:
            return False
    return True

def check_key_accuracy(
    progression_str: str,
    ground_truth_key: str
) -> bool:
    """Check if all chords belong to the correct key vocabulary."""
    chords = progression_str.split()

    if ground_truth_key == "major":
        return all(chord in MAJOR_CHORDS for chord in chords)
    elif ground_truth_key == "minor":
        return all(chord in MINOR_CHORDS for chord in chords)

    return False

def main():
    """Main evaluation function."""
    model, tokenizer = load_model_and_tokenizer(MODEL_DIR)
    val_data = load_data(VAL_METADATA_FILE)
    results_list = generate_predictions(model, tokenizer, val_data)

    print("\nCalculating metrics...")

    bleu_metric = evaluate.load("sacrebleu")
    rouge_metric = evaluate.load("rouge")

    predictions_str = []
    references_str_bleu = []
    references_str_rouge = []

    total_samples = len(results_list)
    valid_progressions = 0
    correct_key = 0

    for item in results_list:
        pred = item["prediction"]
        truth = item["ground_truth"]

        predictions_str.append(pred)
        references_str_bleu.append([truth])
        references_str_rouge.append(truth)

        if is_progression_valid(pred):
            valid_progressions += 1
            truth_key = item["metadata"]["key_type"]
            if check_key_accuracy(pred, truth_key):
                correct_key += 1

    bleu_score = bleu_metric.compute(
        predictions=predictions_str,
        references=references_str_bleu
    )["score"]

    rouge_scores = rouge_metric.compute(
        predictions=predictions_str,
        references=references_str_rouge
    )

    validity_rate = (valid_progressions / total_samples) * 100
    key_accuracy = (correct_key / valid_progressions) * 100 if valid_progressions > 0 else 0

    report = {
        "model": MODEL_DIR,
        "total_samples": total_samples,
        "nlp_metrics": {
            "sacrebleu": f"{bleu_score:.2f}",
            "rouge1_f1": f"{rouge_scores['rouge1'] * 100:.2f}",
            "rouge2_f1": f"{rouge_scores['rouge2'] * 100:.2f}",
            "rougeL_f1": f"{rouge_scores['rougeL'] * 100:.2f}",
        },
        "music_quality_metrics": {
            "validity_rate_percent": f"{validity_rate:.2f}%",
            "key_accuracy_percent": f"{key_accuracy:.2f}% (of valid progressions)"
        },
        "all_predictions": results_list
    }

    print("\n--- Evaluation Report ---")
    print(json.dumps(report, indent=2))
    print("-------------------------\n")

    with open(RESULTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)

    print(f"Detailed results saved to {RESULTS_FILE}")
    print("Evaluation complete.")

if __name__ == "__main__":
    main()
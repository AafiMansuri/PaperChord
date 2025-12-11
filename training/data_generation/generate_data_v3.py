import json
import random
import os
from typing import List, Set, Dict, Any
from schemas import KeyType, Pattern, GenreSpec
from genre_patterns import get_genre_specs

DATA_DIR = "training\\data_generation\\datasets\\v3"  
TRAIN_FILE = os.path.join(DATA_DIR, "train_data.json")
VAL_FILE = os.path.join(DATA_DIR, "val_data.json")
TRAIN_META_FILE = os.path.join(DATA_DIR, "train_metadata.json")
VAL_META_FILE = os.path.join(DATA_DIR, "val_metadata.json")

TRAIN_SPLIT = 0.9
PROMPTS_PER_PATTERN = 100

INTENTS = [
    "Create", "Generate", "Make", "Give me", "I need", "Write", "I want",
    "Show me", "Draft", "Can I get", "Compose", "Produce"
]

DESCRIPTORS = [
    "a progression", "some chords", "a chord progression", "a 4-bar loop",
    "a sequence", "a chord sequence", "a pattern", "a loop"
]

KEY_ADJECTIVES = {
    KeyType.MAJOR: [
        "major key", "happy", "uplifting", "bright", "hopeful", 
        "positive", "warm", "sunny", "open"
    ],
    KeyType.MINOR: [
        "minor key", "dark", "sad", "moody", "menacing", 
        "serious", "melancholic", "tense", "emotional"
    ]
}

KEY_PHRASES = {
    KeyType.MAJOR: ["in a major key", "with a major feel", "that sounds happy"],
    KeyType.MINOR: ["in a minor key", "with a minor feel", "that sounds sad"]
}

def generate_prompts(
    pattern: Pattern,
    genre: str,
    genre_moods: List[str]
) -> Set[str]:
    """Generate a set of unique prompts for a single pattern."""
    prompts = set()

    desc_words = pattern.description.lower().replace(",", "").replace(".", "").split()
    relevant_moods = [m for m in genre_moods if m in desc_words]

    if not relevant_moods:
        relevant_moods = [random.choice(genre_moods)]

    key_adj = KEY_ADJECTIVES[pattern.key_type]
    key_phrase = KEY_PHRASES[pattern.key_type]

    while len(prompts) < PROMPTS_PER_PATTERN:
        mood = random.choice(relevant_moods)
        intent = random.choice(INTENTS)
        descriptor = random.choice(DESCRIPTORS)
        k_adj = random.choice(key_adj)
        k_phrase = random.choice(key_phrase)

        t2 = f"{intent} a {k_adj} {mood} {genre} {descriptor}"
        t3 = f"{intent} a {genre} {descriptor} {k_phrase}"
        t4 = f"{mood} {genre} {descriptor}"
        t5 = f"{k_adj} {genre} {descriptor}"
        t7 = f"{intent} a {genre} {descriptor} with a {mood} vibe"

        prompts.update([
            t2.lower(),
            t3.lower(),
            t4.lower(),
            t5.lower(),
            t7.lower()
        ])

        if len(prompts) >= PROMPTS_PER_PATTERN:
            break

    return set(list(prompts)[:PROMPTS_PER_PATTERN])


def save_json(data: List[Dict[str, Any]], filepath: str):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(data)} records to {filepath}")

def main():
    print("Starting V3 Synthetic Dataset Generation...")
    os.makedirs(DATA_DIR, exist_ok=True)

    genre_specs = get_genre_specs()
    all_data = []

    for spec in genre_specs:
        print(f"...Processing genre: {spec.name} (Moods: {len(spec.moods)})")
        all_patterns = spec.major_patterns + spec.minor_patterns

        for pattern in all_patterns:
            output_progression = " ".join(pattern.roman)

            metadata = {
                "pattern_id": pattern.id,
                "genre": spec.name,
                "key_type": pattern.key_type.value,
                "description": pattern.description,
                "progression": output_progression
            }

            prompts = generate_prompts(pattern, spec.name, spec.moods)

            for prompt in prompts:
                t5_record = {
                    "input": prompt,
                    "output": output_progression
                }

                metadata_record = {
                    "input_prompt": prompt,
                    "output_progression": output_progression,
                    "metadata": metadata
                }

                all_data.append((t5_record, metadata_record))

    print(f"\nGenerated {len(all_data)} total pairs.")

    random.shuffle(all_data)

    split_index = int(len(all_data) * TRAIN_SPLIT)
    train_data = all_data[:split_index]
    val_data = all_data[split_index:]

    print(f"Training samples: {len(train_data)}")
    print(f"Validation samples: {len(val_data)}")

    save_json([x[0] for x in train_data], TRAIN_FILE)
    save_json([x[0] for x in val_data], VAL_FILE)
    save_json([x[1] for x in train_data], TRAIN_META_FILE)
    save_json([x[1] for x in val_data], VAL_META_FILE)

    print("\nDataset generation complete!")

if __name__ == "__main__":
    main()
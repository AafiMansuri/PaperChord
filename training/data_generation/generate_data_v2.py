import json
import random
import os
from typing import List, Set, Dict, Any

from schemas import KeyType, Pattern, GenreSpec
from genre_patterns import get_genre_specs

DATA_DIR = "src\\data_generation\\datasets\\v2"
TRAIN_FILE = os.path.join(DATA_DIR, "train_data.json")
VAL_FILE = os.path.join(DATA_DIR, "val_data.json")
TRAIN_META_FILE = os.path.join(DATA_DIR, "train_metadata.json")
VAL_META_FILE = os.path.join(DATA_DIR, "val_metadata.json")

TRAIN_SPLIT = 0.9
PROMPTS_PER_PATTERN = 100

INTENTS = [
    "Create", "Generate", "Make", "Give me", "I need", "Write", "I want",
    "Show me", "Draft", "Can I get"
]

DESCRIPTORS = [
    "a progression", "some chords", "a chord progression", "a 4-bar loop",
    "a sequence", "a chord sequence"
]

KEY_ADJECTIVES = {
    KeyType.MAJOR: ["major key", "happy", "uplifting", "bright"],
    KeyType.MINOR: ["minor key", "dark", "sad", "moody", "menacing"]
}

KEY_PHRASES = {
    KeyType.MAJOR: ["in a major key", "with a major feel"],
    KeyType.MINOR: ["in a minor key", "with a minor feel"]
}

def generate_prompts(
    pattern: Pattern,
    genre: str,
    genre_moods: List[str]
) -> Set[str]:
    """Generate a set of unique prompts for a single pattern."""
    prompts = set()

    desc_words = set(pattern.description.lower().split())
    relevant_moods = [m for m in genre_moods if m in desc_words]
    if not relevant_moods:
        relevant_moods = [random.choice(genre_moods)]

    key_adj = KEY_ADJECTIVES[pattern.key_type]
    key_phrase = KEY_PHRASES[pattern.key_type]

    while len(prompts) < PROMPTS_PER_PATTERN:
        p1 = f"{random.choice(INTENTS)} a {random.choice(relevant_moods)} {genre} {random.choice(DESCRIPTORS)}"
        prompts.add(p1.lower())

        p2 = f"{random.choice(INTENTS)} a {random.choice(key_adj)} {genre} {random.choice(DESCRIPTORS)}"
        prompts.add(p2.lower())

        p3 = f"{random.choice(INTENTS)} a {genre} {random.choice(DESCRIPTORS)} {random.choice(key_phrase)}"
        prompts.add(p3.lower())

        p4 = f"{random.choice(relevant_moods)} {random.choice(key_adj)} {genre}"
        prompts.add(p4.lower())

        p5 = f"{random.choice(relevant_moods)} {genre}"
        prompts.add(p5.lower())

        p6 = f"{random.choice(key_adj)} {genre}"
        prompts.add(p6.lower())

        p7 = f"{random.choice(INTENTS)} {random.choice(DESCRIPTORS)} {random.choice(key_phrase)} and {random.choice(relevant_moods)}"
        prompts.add(p7.lower())

        if len(prompts) / PROMPTS_PER_PATTERN > 0.9 and len(prompts) % 7 == 0:
            break

    return prompts


def save_json(data: List[Dict[str, Any]], filepath: str):
    """Save data to a JSON file."""
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Successfully saved {len(data)} records to {filepath}")

def main():
    """Main data generation function."""
    print("Starting synthetic dataset generation...")
    os.makedirs(DATA_DIR, exist_ok=True)

    genre_specs = get_genre_specs()
    all_data = []

    for spec in genre_specs:
        print(f"...Processing genre: {spec.name}")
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

    print(f"\nGenerated a total of {len(all_data)} prompt/progression pairs.")

    random.shuffle(all_data)

    split_index = int(len(all_data) * TRAIN_SPLIT)
    train_data = all_data[:split_index]
    val_data = all_data[split_index:]
    
    print(f"Training set size: {len(train_data)}")
    print(f"Validation set size: {len(val_data)}")

    t5_train = [item[0] for item in train_data]
    meta_train = [item[1] for item in train_data]
    t5_val = [item[0] for item in val_data]
    meta_val = [item[1] for item in val_data]

    save_json(t5_train, TRAIN_FILE)
    save_json(t5_val, VAL_FILE)
    save_json(meta_train, TRAIN_META_FILE)
    save_json(meta_val, VAL_META_FILE)
    
    print("\nAll files generated successfully!")

if __name__ == "__main__":
    main()
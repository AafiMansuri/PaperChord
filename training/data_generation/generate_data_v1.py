import json
import random
from typing import List, Dict
from dataclasses import dataclass, asdict

from genre_patterns import (
    TRAP_MINOR_PATTERNS, TRAP_MAJOR_PATTERNS,
    POP_MINOR_PATTERNS, POP_MAJOR_PATTERNS,
    RNB_MINOR_PATTERNS, RNB_MAJOR_PATTERNS
)

MOOD_DESCRIPTORS = {
    "dark": ["dark", "ominous", "sinister", "brooding", "menacing"],
    "uplifting": ["uplifting", "bright", "happy", "cheerful", "positive"],
    "smooth": ["smooth", "silky", "mellow", "laid-back", "chill"],
    "aggressive": ["aggressive", "hard", "intense", "heavy", "fierce"],
    "emotional": ["emotional", "heartfelt", "passionate", "moving", "deep"],
    "atmospheric": ["atmospheric", "ambient", "spacey", "ethereal", "dreamy"],
    "melancholic": ["melancholic", "sad", "sorrowful", "wistful", "pensive"],
    "moody": ["moody", "brooding", "contemplative", "introspective"],
    "minimal": ["minimal", "sparse", "simple", "stripped", "bare"],
    "hypnotic": ["hypnotic", "trance-like", "mesmerizing", "repetitive"],
    "dramatic": ["dramatic", "theatrical", "epic", "grand", "powerful"],
    "bouncy": ["bouncy", "playful", "energetic", "lively", "fun"],
    "jazzy": ["jazzy", "jazz-influenced", "sophisticated", "complex"],
    "soulful": ["soulful", "gospel", "spiritual", "heartfelt", "deep"],
    "groovy": ["groovy", "funky", "rhythmic", "danceable"],
    "sultry": ["sultry", "sensual", "seductive", "intimate", "warm"],
    "anthemic": ["anthemic", "triumphant", "victorious", "powerful", "epic"],
    "nostalgic": ["nostalgic", "retro", "vintage", "classic", "timeless"],
    "eerie": ["eerie", "creepy", "unsettling", "dissonant", "haunting"],
    "floating": ["floating", "drifting", "weightless", "airy", "suspended"],
    "building": ["building", "ascending", "rising", "growing", "evolving"],
    "crossover": ["crossover", "fusion", "hybrid", "blended", "mixed"],
    "alternative": ["alternative", "indie", "unconventional", "different"],
    "modern": ["modern", "contemporary", "current", "fresh", "new"],
    "classic": ["classic", "traditional", "timeless", "standard"],
    "mellow": ["mellow", "relaxed", "calm", "peaceful", "serene"],
    "intense": ["intense", "powerful", "strong", "forceful", "vigorous"],
    "neo-soul": ["neo-soul", "neo", "contemporary soul", "modern soul"],
    "gospel": ["gospel", "gospel-influenced", "church", "spiritual"],
    "radio-friendly": ["radio-friendly", "accessible", "mainstream", "commercial"],
    "dance": ["dance", "club", "dancefloor", "party"],
    "ballad": ["ballad", "slow", "romantic", "tender"],
    "drill": ["drill", "uk drill", "chicago drill", "hard"],
    "melodic": ["melodic", "tuneful", "musical", "harmonic"]
}

PATTERN_CHARACTERISTICS = {
    "resolution": ["resolution", "resolve", "conclusion", "ending"],
    "tension": ["tension", "suspense", "anticipation", "build-up"],
    "movement": ["movement", "motion", "progression", "flow"],
    "color": ["color", "tone", "shade", "texture"],
    "lifted": ["lifted", "elevated", "raised", "upward"],
    "descending": ["descending", "falling", "dropping", "downward"],
    "ascending": ["ascending", "rising", "climbing", "upward"],
    "extended": ["extended", "prolonged", "sustained", "held"],
    "deceptive": ["deceptive", "unexpected", "surprise", "twist"]
}

GENRE_STYLES = {
    "trap": ["trap", "trap music", "trap beat", "trap style", "trap production", "808", "trap vibe"],
    "pop": ["pop", "pop music", "pop song", "pop style", "popular music", "mainstream", "commercial"],
    "rnb": ["rnb", "r&b", "rhythm and blues", "soul", "neo-soul", "contemporary r&b", "soul music"]
}

GENRE_STYLES = {
    "trap": ["trap", "trap music", "trap beat", "trap style", "trap production"],
    "pop": ["pop", "pop music", "pop song", "pop style", "popular music"],
    "rnb": ["rnb", "r&b", "rhythm and blues", "soul", "neo-soul"]
}

def extract_moods_from_description(description):
    """Extract applicable moods from a pattern description."""
    description_lower = description.lower()
    found_moods = []

    for mood, synonyms in MOOD_DESCRIPTORS.items():
        for synonym in synonyms:
            if synonym in description_lower:
                found_moods.append(mood)
                break

    if "minor" in description_lower or "major" in description_lower:
        if "minor" in description_lower and "dark" not in found_moods:
            found_moods.append("dark")
        if "major" in description_lower and "uplifting" not in found_moods:
            found_moods.append("uplifting")

    for characteristic, terms in PATTERN_CHARACTERISTICS.items():
        for term in terms:
            if term in description_lower:
                if characteristic in ["resolution", "lifted", "ascending"]:
                    if "uplifting" not in found_moods:
                        found_moods.append("uplifting")
                elif characteristic in ["tension", "descending"]:
                    if "dramatic" not in found_moods:
                        found_moods.append("dramatic")
    
    return found_moods if found_moods else ["atmospheric"]

def generate_text_variations(pattern, genre, scale_type, num_variations=50):
    """Generate varied text descriptions for a pattern."""
    variations = []

    applicable_moods = extract_moods_from_description(pattern.description)

    if len(applicable_moods) < 2:
        if scale_type == "minor":
            if "dark" not in applicable_moods:
                applicable_moods.append("dark")
            if "emotional" not in applicable_moods:
                applicable_moods.append("emotional")
        else:
            if "uplifting" not in applicable_moods:
                applicable_moods.append("uplifting")
            if "smooth" not in applicable_moods:
                applicable_moods.append("smooth")

    natural_count = int(num_variations * 0.6)
    structured_count = int(num_variations * 0.3)
    minimal_count = num_variations - natural_count - structured_count

    for _ in range(natural_count):
        mood = random.choice(applicable_moods)
        mood_word = random.choice(MOOD_DESCRIPTORS[mood])
        genre_word = random.choice(GENRE_STYLES[genre])
        
        templates = [
            f"create a {mood_word} {genre_word} progression",
            f"make a {mood_word} {scale_type} {genre_word}",
            f"generate {mood_word} {genre_word} chords",
            f"I need a {mood_word} {genre_word}",
            f"give me something {mood_word} for {genre_word}",
            f"write a {genre_word} that sounds {mood_word}",
            f"{mood_word} {genre_word} beat please",
            f"looking for {mood_word} {genre_word} vibes",
            f"can you make a {mood_word} {genre_word}",
            f"I want {mood_word} {genre_word} chords",
        ]
        text = random.choice(templates)
        variations.append(text)

    for _ in range(structured_count):
        mood = random.choice(applicable_moods)
        mood_word = random.choice(MOOD_DESCRIPTORS[mood])
        templates = [
            f"{genre} {scale_type} progression",
            f"{scale_type} {genre} with {mood_word} mood",
            f"{genre} style, {mood_word} feeling",
            f"{mood_word} {genre} in {scale_type}",
            f"{genre}: {mood_word}, {scale_type}",
        ]
        text = random.choice(templates)
        variations.append(text)

    for _ in range(minimal_count):
        templates = [
            f"{genre} progression",
            f"{genre} chords",
            f"make {genre}",
            f"{genre}",
        ]
        text = random.choice(templates)
        variations.append(text)

    random.shuffle(variations)
    return variations

def create_training_example(pattern, genre, scale_type, text):
    """Create a single training example."""
    return {
        "input": f"generate chords: {text}",
        "output": " ".join(pattern.roman),
        "metadata": {
            "pattern_id": pattern.id,
            "genre": genre,
            "scale_type": scale_type,
            "description": pattern.description
        }
    }

def generate_dataset():
    """Generate the complete dataset."""
    all_examples = []

    pattern_groups = [
        ("trap", "minor", TRAP_MINOR_PATTERNS),
        ("trap", "major", TRAP_MAJOR_PATTERNS),
        ("pop", "minor", POP_MINOR_PATTERNS),
        ("pop", "major", POP_MAJOR_PATTERNS),
        ("rnb", "minor", RNB_MINOR_PATTERNS),
        ("rnb", "major", RNB_MAJOR_PATTERNS),
    ]
    
    for genre, scale_type, patterns in pattern_groups:
        print(f"Processing {genre} {scale_type}...")

        for pattern in patterns:
            variations = generate_text_variations(
                pattern, genre, scale_type, num_variations=50
            )

            for text in variations:
                example = create_training_example(
                    pattern, genre, scale_type, text
                )
                all_examples.append(example)

    random.shuffle(all_examples)

    split_idx = int(len(all_examples) * 0.9)
    train_data = all_examples[:split_idx]
    val_data = all_examples[split_idx:]
    
    print(f"\nDataset generated:")
    print(f"Total examples: {len(all_examples)}")
    print(f"Training: {len(train_data)}")
    print(f"Validation: {len(val_data)}")

    with open("train_data_metadata.json", "w") as f:
        json.dump(train_data, f, indent=2)
    
    with open("val_data_metadata.json", "w") as f:
        json.dump(val_data, f, indent=2)

    train_simple = [
        {"input": ex["input"], "output": ex["output"]} 
        for ex in train_data
    ]
    val_simple = [
        {"input": ex["input"], "output": ex["output"]} 
        for ex in val_data
    ]
    
    with open("train_data.json", "w") as f:
        json.dump(train_simple, f, indent=2)
    
    with open("val_data.json", "w") as f:
        json.dump(val_simple, f, indent=2)

    print("\nDataset Statistics:")
    genre_counts = {}
    scale_counts = {"major": 0, "minor": 0}
    
    for ex in all_examples:
        g = ex["metadata"]["genre"]
        s = ex["metadata"]["scale_type"]
        genre_counts[g] = genre_counts.get(g, 0) + 1
        scale_counts[s] += 1
    
    print("By genre:", genre_counts)
    print("By scale:", scale_counts)
    
    return train_data, val_data

if __name__ == "__main__":
    train_data, val_data = generate_dataset()

    print("\nSample training examples:")
    for i in range(5):
        example = train_data[i]
        print(f"\nExample {i+1}:")
        print(f"Input: {example['input']}")
        print(f"Output: {example['output']}")
        print(f"Pattern: {example['metadata']['pattern_id']}")
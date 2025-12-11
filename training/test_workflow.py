from src.data_generation.music_theory_rules import transpose_progression
from src.midi_generator import create_midi_file

scenarios = [
    {
        "name": "test_trap_dark",
        "key": "C minor",
        "roman": ["i", "VI", "iv", "v"]
    },
    {
        "name": "test_pop_emotional",
        "key": "F major",
        "roman": ["I", "V", "vi", "IV"] 
    },
    {
        "name": "test_rnb_diminished",
        "key": "G minor",
        "roman": ["i", "iidim", "v", "i"] 
    }
]

print("--- Starting Manual Sanity Check ---")

for s in scenarios:
    print(f"Processing {s['name']}...")
    real_chords = transpose_progression(s['roman'], s['key'])
    print(f"  -> Transposed to: {real_chords}")
    
    filename = f"{s['name']}.mid"
    create_midi_file(real_chords, filename)

print("\n✅ Done! Open the .mid files in FL Studio to verify.")
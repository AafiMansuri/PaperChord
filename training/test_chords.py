from data_generation.music_theory_rules import transpose_progression
from midi_generator import create_midi_file

roman=["vi", "I", "iii", "IV"]
# roman = roman.split()
print(roman)
key = "D major"
result = transpose_progression(roman, key)


filename = f"test.mid"
create_midi_file(result, filename)

print(result)


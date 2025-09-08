import json
import random

# File paths
input_file = "instruction_output.json"
output_file = "instruction_output_sample.json"

# Percentage of data to extract
sample_percentage = 0.10


with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)


if isinstance(data, dict):
    print("Your JSON seems to be a dictionary, extracting values...")
    data = list(data.values())

# Shuffle and select 10%
sample_size = int(len(data) * sample_percentage)
sample_data = random.sample(data, sample_size)


with open(output_file, "w", encoding="utf-8") as f:
    json.dump(sample_data, f, indent=4, ensure_ascii=False)

print(f"Saved {sample_size} entries (10%) to '{output_file}'")

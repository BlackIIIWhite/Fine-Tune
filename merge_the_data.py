import os
import json
import random
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed


def load_json(file_path):
    """Load a JSON file and return its content."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        print(f" Loaded {file_path} ({len(data)} items)")
        return data
    except Exception as e:
        print(f" Failed to load {file_path}: {e}")
        return []


def merge_json_files(input_dir=".", output_file="merged_dataset.json"):
    """Merge multiple JSON files into one shuffled JSON file (parallel)."""
    json_files = list(Path(input_dir).glob("*.json"))

    if not json_files:
        print(" No JSON files found to merge.")
        return

    print(f"\nFound {len(json_files)} JSON files to merge...\n")

    all_data = []
    with ProcessPoolExecutor() as executor:
        futures = [executor.submit(load_json, file) for file in json_files]

        for future in as_completed(futures):
            result = future.result()
            if result:
                all_data.extend(result)

    
    random.shuffle(all_data)

    # Save merged JSON
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(all_data, f, ensure_ascii=False, indent=4)

    print(f"\nMerged JSON saved as '{output_file}' with {len(all_data)} items.\n")


if __name__ == "__main__":
    merge_json_files(input_dir=".", output_file="final_merged_dataset.json")
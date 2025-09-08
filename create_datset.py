import os
import json
import pandas as pd
import random
from bs4 import BeautifulSoup
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed


def process_file(f, language, extension, status):
    Data = []
    try:
        file_name_with_extension = os.path.basename(f)
        file_name, _ = os.path.splitext(file_name_with_extension)
        print(f"Processing: {file_name_with_extension}")

    
        with open(f, 'r', encoding='utf-8') as file:
            html = file.read()
        soup = BeautifulSoup(html, 'html.parser')
        plain_text = soup.get_text()

        c_path = Path(f'data/{file_name}/{language}')
        if not c_path.exists():
            print(f" Skipped: code folder missing for '{file_name}'")
            return []

        meta_file = f'metadata/{file_name}.csv'
        if not os.path.exists(meta_file):
            print(f" Skipped: metadata file missing for '{file_name}'")
            return []

        meta_data = pd.read_csv(meta_file)
        code_files = c_path.rglob(f'*.{extension}')

        for c in code_files:
            try:
                code_file_name_with_extension = os.path.basename(c)
                code_file_name, _ = os.path.splitext(code_file_name_with_extension)

                filtered = meta_data[
                    (meta_data["submission_id"] == code_file_name) &
                    (meta_data["problem_id"] == file_name) &
                    (meta_data["status"] == status)
                ]

                if not filtered.empty:
                    with open(c, 'r', encoding='utf-8') as code:
                        code_text = code.read()

                    Data.append({
                        "instruction": plain_text,
                        "output": code_text,
                        "status": status,
                        "language": language
                    })
            except Exception as inner_error:
                print(f"  Error with code file '{c}': {inner_error}")
                continue

    except Exception as e:
        print(f"Failed to process file '{f}': {e}")
    else:
        if Data:
            print(f"Done: {file_name_with_extension} ({len(Data)} samples)")
        else:
            print(f" No matching code for: {file_name_with_extension}")
    return Data


def set_data(language, extension, status):
    all_data = []
    p = Path('problem_descriptions')
    files = list(p.rglob('*.html'))

    print(f"\nStarting processing for status: '{status}' with {len(files)} problems\n")

    with ProcessPoolExecutor() as executor:
        futures = [executor.submit(process_file, f, language, extension, status) for f in files]

        for future in as_completed(futures):
            result = future.result()
            if result:
                all_data.extend(result)

    random.shuffle(all_data)
    output_file = f'{language}dataset_of{status}.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(all_data, f, ensure_ascii=False, indent=4)
    print(f"\n Data saved to '{output_file}' with {len(all_data)} items.\n")


if __name__ == '__main__':
    from multiprocessing import freeze_support
    freeze_support()

    statuses = [
        "Accepted",
        "Wrong Answer",
        "Compile Error",
        "Runtime Error",
        "WA: Presentation Error",
        "Time Limit Exceeded"
    ]

    for status in statuses:
        set_data('C','c',status)
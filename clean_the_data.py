import json
import re

with open("instruction_output_sample.json", "r", encoding="utf-8") as f:
    data = json.load(f)

def clean_text(text):
    
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)  
    text = re.sub(r'\s+', ' ', text)  
    return text.strip()

cleaned_data = [
    {
        "instruction": clean_text(item["instruction"]),
        "output": clean_text(item["output"]),
    }
    for item in data
]

with open("cleaned_instruction_data.json", "w", encoding="utf-8") as f:
    json.dump(cleaned_data, f, indent=2)
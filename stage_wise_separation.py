import json
from concurrent.futures import ProcessPoolExecutor, as_completed

# Function to filter and extract required data
def process_entry(entry):
        return {
            "instruction": entry.get("instruction", ""),    # comment the instruction for stage 2
            # "output": entry.get("output", "")  # Uncomment the output for stage 2 
        }

def stream_json_array(file_path):
    """Generator to stream JSON array elements one by one."""
    decoder = json.JSONDecoder()
    with open(file_path, "r", encoding="utf-8") as f:
        buffer = ""
        for char in iter(lambda: f.read(1), ''):
            if char == "[":
                break


        while True:
            chunk = f.read(1024 * 1024)  
            if not chunk:
                break
            buffer += chunk
            while True:
                buffer = buffer.lstrip()
                if buffer.startswith("]"):
                    return
                try:
                    obj, idx = decoder.raw_decode(buffer)
                    yield obj
                    buffer = buffer[idx:]
                    buffer = buffer.lstrip(",\n\r ")
                except json.JSONDecodeError:
                    break

def process_batch(batch):
    return [process_entry(entry) for entry in batch if entry is not None]

def write_results(results, out_file, first_entry):
    for r in results:
        if r is not None:
            if not first_entry:
                out_file.write(",\n")
            json.dump(r, out_file, ensure_ascii=False)
            first_entry = False
    return first_entry

def filter_json(input_file, output_file, workers=4, chunk_size=5000):
    first_entry = True
    with open(output_file, "w", encoding="utf-8") as out:
        out.write("[\n")  
        with ProcessPoolExecutor(max_workers=workers) as executor:
            batch = []
            futures = []

            for entry in stream_json_array(input_file):
                batch.append(entry)
                if len(batch) >= chunk_size:
                    futures.append(executor.submit(process_batch, batch))
                    batch = []

                for future in as_completed(futures):
                    first_entry = write_results(future.result(), out, first_entry)
                    futures.remove(future)

            if batch:
                futures.append(executor.submit(process_batch, batch))

            for future in as_completed(futures):
                first_entry = write_results(future.result(), out, first_entry)

        out.write("\n]")  
    print(f"Filtered data saved to {output_file}")

if __name__ == "__main__":
    filter_json("cleaned_instruction_data.json", "cleanes_instruction.json", workers=4, chunk_size=5000)


# Fine-Tune

# amit-s-agrahari-coder-lora-v1

This repository contains `amit-s-agrahari-coder-lora-v1`, a fine-tuned LoRA adapter built on top of the [`deepseek-ai/deepseek-coder-1.3b-base`](https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-base) model. The model is trained to generate and review code effectively, with emphasis on structured reasoning, correctness, and readability.  

---

## Overview

- **Base Model:** `deepseek-ai/deepseek-coder-1.3b-base`
- **Adapter Type:** LoRA
- **Task:** Code generation, review, and refinement  
- **License:** MIT
- **Owner:** [BlackIIIWhite](https://huggingface.co/BlackIIIWhite)  
- **Model ID:** `BlackIIIWhite/amit-s-agrahari-coder-lora-v1`

This adapter improves the base model's ability to:
1. Generate **high-quality Python and general-purpose code**.
2. Perform **step-by-step reasoning** for algorithmic problems.
3. Offer **code reviews** with optimization suggestions.

---

## Training Process

Training was done in **3 stages** to ensure progressive refinement:

### 🔹 Stage 1: Instruction Fine-Tuning
- Model trained **only on instruction data**.
- Goal: Teach the model to follow detailed instructions step-by-step.
- Focused on reasoning, problem interpretation, and structured responses.

### 🔹 Stage 2: Code Syntax Training
- Model trained **only on code datasets**.
- Goal: Help the model understand coding syntax, structures, and best practices.
- Strengthened the foundation for multiple programming languages.

### 🔹 Stage 3: Combined Instruction + Code Training
- Model trained on **both instruction and code datasets**.
- Goal: Achieve a **balanced skillset** for:
  - Generating code with explanations
  - Reviewing and optimizing code
  - Following instructions to solve complex problems

---

---

## How to Use

```python
from peft import PeftModel
from transformers import AutoTokenizer, AutoModelForCausalLM
import re
import time
import sys

# Load base model
base_model = AutoModelForCausalLM.from_pretrained("deepseek-ai/deepseek-coder-1.3b-base")
tokenizer = AutoTokenizer.from_pretrained("deepseek-ai/deepseek-coder-1.3b-base")

# Load LoRA adapter
model = PeftModel.from_pretrained(base_model, "BlackIIIWhite/amit-s-agrahari-coder-lora-v1")

# Generate code
prompt = "Write a Python function to calculate Fibonacci numbers using memoization."
inputs = tokenizer(prompt, return_tensors="pt")
outputs = model.generate(**inputs, max_length=200)

text = output[0]['generated_text']
match = re.search(r'### Solution:\n```c\n(.*?)```', text, re.S)

if match:
    c_code = match.group(1)
    print("Extracted C Code:\n")
    for char in c_code:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.02)  
    print() 
else:
    print("No C code found.")

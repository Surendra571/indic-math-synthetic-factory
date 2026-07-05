import json
import re
from datasets import load_dataset

def clean_gsm8k_answer(answer_string):
    """Extracts the final numeric answer after the '####' marker in GSM8K."""
    if "####" in answer_string:
        return answer_string.split("####")[-1].strip()
    # Fallback if marker is missing: extract last sequence of digits
    digits = re.findall(r'\d+', answer_string)
    return digits[-1] if digits else "0"

def build_50_samples():
    print("Fetching raw math problems from GSM8K...")
    # Load the training split of GSM8K
    dataset = load_dataset("gsm8k", "main", split="train")
    
    seed_data = []
    count = 0
    
    for item in dataset:
        if count >= 50:
            break
            
        clean_ans = clean_gsm8k_answer(item['answer'])
        
        # Ensure the question isn't excessively long for quick API processing
        if len(item['question']) < 300:
            count += 1
            seed_data.append({
                "problem_id": f"gsm8k_{count:03d}",
                "question": item['question'].strip(),
                "expected_answer": clean_ans
            })
            
    # Save directly into your seed folder
    output_path = "data/seed/math_problems.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(seed_data, f, indent=2, ensure_ascii=False)
        
    print(f"Successfully generated 50 seed samples at: {output_path}")

if __name__ == "__main__":
    build_50_samples()
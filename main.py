import os
import json
import time
from tqdm import tqdm
from src.generator import IndicDataGenerator
from src.validator import PostTrainingValidator
from src.exporter import DatasetExporter

def run_factory():
    print("--- Initializing Indic Math Synthetic Factory ---")
    
    # Automatically create missing directories
    os.makedirs("data/seed", exist_ok=True)
    os.makedirs("data/generated", exist_ok=True)
    os.makedirs("data/finalized", exist_ok=True)
    
    # 1. Read Seed Samples
    with open("data/seed/math_problems.json", "r") as f:
        seed_problems = json.load(f)
        
    # SCALE DOWN: Take only the first 5 or 10 samples to respect free tier daily limits
    test_limit = 5 
    seed_problems = seed_problems[:test_limit]
    print(f"Loaded {len(seed_problems)} seed samples for rate-limited testing.")
        
    generator = IndicDataGenerator()
    validated_dataset = []
    
    # 2. Processing Loop
    for item in tqdm(seed_problems, desc="Processing datasets"):
        raw_output = generator.generate_indic_sample(
            english_question=item["question"], 
            expected_answer=item["expected_answer"]
        )
        
        # If we hit a rate limit, pause and try one more time before dropping
        if raw_output is None:
            print("\n[Rate Limit Detected] Pausing for 20 seconds to reset API window...")
            time.sleep(20)
            raw_output = generator.generate_indic_sample(
                english_question=item["question"], 
                expected_answer=item["expected_answer"]
            )
        
        # Save raw dump
        with open(f"data/generated/{item['problem_id']}_raw.json", "w", encoding="utf-8") as f:
            json.dump(raw_output, f, ensure_ascii=False, indent=4)
            
        # 3. Apply validation heuristics
        is_valid, reason = PostTrainingValidator.validate_sample(raw_output, item["expected_answer"])
        
        if is_valid:
            raw_output["problem_id"] = item["problem_id"]
            raw_output["source_english_prompt"] = item["question"]
            validated_dataset.append(raw_output)
        else:
            print(f"\n[Dropped Sample {item['problem_id']}]: {reason}")
            
        # Safety sleep between requests to avoid hitches (3 seconds per loop)
        time.sleep(4)
            
    # 4. Save Finalized Outputs
    DatasetExporter.save_to_formats(validated_dataset, "data/finalized/indic_math_dataset")
    print(f"\nSuccessfully curated {len(validated_dataset)} out of {len(seed_problems)} samples.")

if __name__ == "__main__":
    run_factory()
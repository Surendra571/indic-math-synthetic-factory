import pandas as pd

class DatasetExporter:
    @staticmethod
    def save_to_formats(validated_records, base_path):
        """Saves data arrays into optimized, distributed tokenization payloads with strict schema forcing."""
        if not validated_records:
            print("No valid records to save.")
            return
            
        # 1. Convert to DataFrame
        df = pd.DataFrame(validated_records)
        
        # 2. Schema Enforcer: Ensure all standard keys exist and are typed as objects/strings
        expected_columns = ["problem_id", "source_english_prompt", "translated_question", "reasoning_steps", "final_answer"]
        
        for col in expected_columns:
            if col not in df.columns:
                df[col] = "" # Create missing column filled with empty strings
            
            # Convert column contents to uniform string objects so PyArrow doesn't crash on mixed types (int vs str)
            df[col] = df[col].astype(str).fillna("")
            
        # Keep only the columns we care about in a strict order
        df = df[expected_columns]
        
        # 3. Save down to training ready JSONL formats
        jsonl_path = f"{base_path}.jsonl"
        df.to_json(jsonl_path, orient="records", lines=True, force_ascii=False)
        
        # 4. Save down to efficient binary Parquet storage
        parquet_path = f"{base_path}.parquet"
        df.to_parquet(parquet_path, engine="pyarrow", index=False)
        
        print(f"\n[Success] Dataset successfully exported!")
        print(f" -> {jsonl_path}")
        print(f" -> {parquet_path}")
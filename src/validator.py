import re

class PostTrainingValidator:
    @staticmethod
    def validate_sample(generated_data, original_expected_answer):
        """Runs heuristic filters to verify text signal and execution correctness using soft matching."""
        if not generated_data:
            return False, "Empty payload"
            
        # 1. Structural Validation
        required_keys = ["translated_question", "reasoning_steps", "final_answer"]
        if not all(key in generated_data for key in required_keys):
            return False, "Missing JSON keys"
            
        # 2. Extract digits from both fields for mathematical consistency check
        # Strips out punctuation and words, leaving only raw numbers
        gen_digits = re.findall(r'\d+', str(generated_data["final_answer"]))
        expected_digits = re.findall(r'\d+', str(original_expected_answer))
        
        if not gen_digits or not expected_digits:
            return False, "Could not extract numeric digits for verification"
            
        # Soft match check: Check if the ground truth answer digit is present in the LLM's response
        target_number = expected_digits[0]
        if target_number not in gen_digits:
            return False, f"Math discrepancy: Target number {target_number} not found in LLM values {gen_digits}"
            
        # 3. Density/Signal check
        if len(str(generated_data["reasoning_steps"])) < 30:
            return False, "Low signal/Reasoning trace too superficial"
            
        return True, "Passed validation"
import os
import json
from google import genai
from google.genai import types
from dotenv import load_dotenv
from src.prompt_templates import INDIC_SYNTHETIC_PROMPT

load_dotenv()

class IndicDataGenerator:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        self.client = genai.Client(api_key=api_key)
        self.model_name = "gemini-2.5-flash"
        
        # Define strict JSON schema structure explicitly as a standard dict
        self.response_schema = {
            "type": "OBJECT",
            "properties": {
                "translated_question": {"type": "STRING"},
                "reasoning_steps": {"type": "STRING"},
                "final_answer": {"type": "STRING"}
            },
            "required": ["translated_question", "reasoning_steps", "final_answer"]
        }

    def generate_indic_sample(self, english_question, expected_answer):
        prompt = INDIC_SYNTHETIC_PROMPT.format(
            question=english_question, 
            expected_answer=expected_answer
        )
        
        try:
            # Force application/json natively using the standard schema dictionary format
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=self.response_schema,
                    temperature=0.1
                ),
            )
            
            if response.text:
                return json.loads(response.text.strip())
            return None
            
        except Exception as e:
            # Check if we are seeing quota blocking logs or configuration hits
            print(f"\n[API Runtime Halt]: {e}")
            return None
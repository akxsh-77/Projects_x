import json
import os
from src.cleaner import clean_raw_text
from src.normalizer import normalize_text
from src.tokenizer import tokenize_and_remove_stopwords

def run_pipeline(input_filepath, output_filepath):
    print(f"Reading raw data from {input_filepath}...")
    
    try:
        with open(input_filepath, 'r', encoding='utf-8') as file:
            raw_text = file.read()
    except FileNotFoundError:
        print("Error: Input file not found.")
        return

    print("Step 1: Cleaning text (removing URLs, emails, special characters)...")
    cleaned_text = clean_raw_text(raw_text)
    
    print("Step 2: Normalizing text (lowercasing, whitespace fixing)...")
    normalized_text = normalize_text(cleaned_text)
    
    print("Step 3: Tokenizing and removing stop words...")
    final_tokens = tokenize_and_remove_stopwords(normalized_text)
    
    # Save the output
    output_data = {
        "original_text_length": len(raw_text),
        "processed_tokens_count": len(final_tokens),
        "tokens": final_tokens
    }
    
    with open(output_filepath, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=4)
        
    print(f"Pipeline complete! Saved processed data to {output_filepath}")

if __name__ == "__main__":
    INPUT_PATH = "data/raw_text.txt"
    OUTPUT_PATH = "data/processed_data.json"
    
    # Create data dir if it doesn't exist
    os.makedirs("data", exist_ok=True)
    
    run_pipeline(INPUT_PATH, OUTPUT_PATH)
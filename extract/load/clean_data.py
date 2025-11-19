import os
import pandas as pd
import json

RAW_FOLDER = "/Users/sidra/Desktop/elt_demyy/data/raw"
CLEANED_FOLDER = "/Users/sidra/Desktop/elt_demyy/extract/load/cleaned"

os.makedirs(CLEANED_FOLDER, exist_ok=True)

def flatten_value(val):
    """
    Recursively flatten nested lists and dicts into a single string.
    """
    if isinstance(val, dict):
        # Convert dict to "key1:value1,key2:value2"
        return ','.join(f"{k}:{flatten_value(v)}" for k, v in val.items())
    elif isinstance(val, list):
        # Convert list items recursively and join by "|"
        return '|'.join(flatten_value(v) for v in val)
    else:
        return str(val)

def clean_file(file_path):
    df = pd.read_csv(file_path)
    
    for col in df.columns:
        df[col] = df[col].apply(flatten_value)
    
    if len(df.columns) > 10:
        df = df.iloc[:, :10]
    
    return df

def main():
    for filename in os.listdir(RAW_FOLDER):
        if filename.endswith(".csv"):
            file_path = os.path.join(RAW_FOLDER, filename)
            print(f"Cleaning {filename}...")
            cleaned_df = clean_file(file_path)
            
            cleaned_file_path = os.path.join(CLEANED_FOLDER, filename)
            cleaned_df.to_csv(cleaned_file_path, index=False)
            print(f"Saved cleaned file to {cleaned_file_path}")

if __name__ == "__main__":
    main()

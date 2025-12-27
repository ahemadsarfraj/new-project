import pandas as pd
import sys

def load_data():
    print("Attempting to load dataset from Hugging Face...")
    print("Note: This requires 'pandas', 'pyarrow', and 'huggingface_hub' libraries.")
    
    dataset_url = "hf://datasets/openai/gdpval/data/train-00000-of-00001.parquet"
    
    try:
        # Login using e.g. `huggingface-cli login` to access this dataset if it's gated
        df = pd.read_parquet(dataset_url)
        
        print("\nSuccessfully loaded dataset!")
        print(f"Shape: {df.shape}")
        print("\nFirst 5 rows:")
        print(df.head())
        print("\nColumns:")
        print(df.columns.tolist())
        
        # Optionally save to local CSV to view easier
        # df.to_csv("gdpval_data.csv", index=False)
        
    except ImportError as e:
        print(f"\nCRITICAL ERROR: Missing Library. {e}")
        print("Run this command to install: pip install pandas pyarrow huggingface_hub")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("If this is an authentication error, please run 'huggingface-cli login' in your terminal.")

if __name__ == "__main__":
    load_data()

"""
Day 064 - AI Text Normalizer
src/pandas_wrapper.py

Wraps normalization logic inside a pandas DataFrame mapping sequence using tqdm progress bars.
CLI entry point.
"""

import sys
import argparse
import pandas as pd
from pathlib import Path
from tqdm import tqdm

from .normalizer import normalize_text

def normalize_column(df: pd.DataFrame, target_col: str) -> pd.DataFrame:
    """Normalizes target text column in the DataFrame in place."""
    df = df.copy()
    if target_col not in df.columns:
        print(f"❌ Column '{target_col}' not found in DataFrame.")
        return df
        
    # Setup progress bar
    tqdm.pandas(desc="✨ Normalizing text")
    df[target_col] = df[target_col].progress_apply(normalize_text)
    
    return df

def main():
    parser = argparse.ArgumentParser(description="AI Text Normalizer")
    parser.add_argument("file", type=Path, help="CSV/JSON file path.")
    parser.add_argument("--col", "-c", required=True, help="Column name containing messy text.")
    parser.add_argument("--output", "-o", type=Path, default=Path("normalized_dataset.csv"), help="Output dataset path.")
    
    args = parser.parse_args()
    
    if not args.file.exists():
        print(f"❌ File not found at {args.file}")
        sys.exit(1)
        
    df = pd.read_csv(args.file) if args.file.suffix.lower() == ".csv" else pd.read_json(args.file)
    
    print(f"⚙️ Starting text normalization on column '{args.col}'...")
    result_df = normalize_column(df, args.col)
    
    result_df.to_csv(args.output, index=False)
    print(f"🎉 Normalized dataset saved to: {args.output}")

if __name__ == "__main__":
    main()

import pandas as pd
import numpy as np
import os

def clean_data(input_file, output_file):
    print(f"Loading data from {input_file}...")
    try:
        df = pd.read_csv(input_file)
    except FileNotFoundError:
        print(f"Error: File {input_file} not found.")
        return

    # 1. Initial Exploration
    print("\n--- Initial Data Info ---")
    print(df.info())
    print("\nMissing values per column:\n", df.isnull().sum())
    print(f"\nInitial row count: {len(df)}")

    # 2. Handling Duplicates
    initial_rows = len(df)
    df.drop_duplicates(inplace=True)
    duplicates_dropped = initial_rows - len(df)
    print(f"\nDropped {duplicates_dropped} duplicate rows.")

    # 3. Handling Missing Values
    # Fill numeric nulls with median
    if df['Annual Income (k$)'].isnull().sum() > 0:
        fill_val = df['Annual Income (k$)'].median()
        df['Annual Income (k$)'].fillna(fill_val, inplace=True)
        print(f"Filled missing Annual Income with median: {fill_val}")

    # Fill categorical nulls with Mode
    if df['Gender'].isnull().sum() > 0:
        mode_val = df['Gender'].mode()[0]
        df['Gender'].fillna(mode_val, inplace=True)
        print(f"Filled missing Gender with mode: {mode_val}")

    # 4. Standardizing Formats
    # Column names
    df.columns = df.columns.str.lower().str.replace(' ', '_').str.replace('(', '').str.replace(')', '').str.replace('$', '')
    print("\nRenamed columns to:", df.columns.tolist())

    # Text values
    if 'gender' in df.columns:
        df['gender'] = df['gender'].str.strip().str.title()
        print("Standardized 'gender' column (strip whitespace, title case).")

    # 5. Data Type Conversion
    # Ensure Age is int
    if 'age' in df.columns:
        df['age'] = df['age'].astype(int)
    
    # 6. Final Inspection
    print("\n--- Final Data Info ---")
    print(df.info())
    print("\nMissing values:\n", df.isnull().sum())
    print(f"Final row count: {len(df)}")

    # 7. Save Output
    df.to_csv(output_file, index=False)
    print(f"\nCleaned data saved to {output_file}")

if __name__ == "__main__":
    clean_data('raw_data.csv', 'cleaned_data.csv')

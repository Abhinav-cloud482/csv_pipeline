import pandas as pd
from transform import clean_data

INPUT_FILE = "data.csv"
OUTPUT_FILE = "cleaned_data.csv"


def extract(file_path):
    print(" Extracting data...")
    return pd.read_csv(file_path)


def load(df, output_path):
    print(" Saving cleaned data...")
    df.to_csv(output_path, index=False)


def run_pipeline():
    df = extract(INPUT_FILE)

    print(" Transforming data...")
    df_clean = clean_data(df)

    load(df_clean, OUTPUT_FILE)

    print(" Pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()
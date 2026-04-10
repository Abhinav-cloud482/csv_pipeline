import pandas as pd

def clean_data(df):
    # Remove duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df['name'] = df['name'].fillna('Unknown')
    df['email'] = df['email'].fillna('noemail@example.com')

    df['age'] = df['age'].fillna(df['age'].mean())
    df['salary'] = df['salary'].fillna(df['salary'].median())

    # Convert dates
    df['join_date'] = pd.to_datetime(df['join_date'], errors='coerce')

    # Remove invalid dates
    df = df.dropna(subset=['join_date'])

    # Clean text
    df['name'] = df['name'].str.strip()

    return df
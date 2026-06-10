import pandas as pd
from datetime import datetime

def save_dataframe_to_csv(df: pd.DataFrame, filename: str):
    df.to_csv(filename, index=False)
    print(f"Data saved to {filename}")

def load_tickers_from_csv(filename: str) -> list:
    try:
        df = pd.read_csv(filename)
        return df.iloc[:, 0].tolist()
    except FileNotFoundError:
        print(f"Error: {filename} not found.")
        return []

def validate_date(date_str: str) -> bool:
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

import pandas as pd

def preprocess(df: pd.DataFrame):
    df = df.copy()
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df.fillna(df.median(numeric_only=True), inplace=True)
    df = pd.get_dummies(df, drop_first=True)
    return df
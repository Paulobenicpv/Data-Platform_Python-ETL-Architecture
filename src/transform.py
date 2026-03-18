
import pandas as pd
import os

def transform_data():
    df = pd.read_csv("data/bronze/raw_data.csv")
    df = df.drop_duplicates()
    df = df.fillna("unknown")

    os.makedirs("data/silver", exist_ok=True)
    df.to_csv("data/silver/clean_data.csv", index=False)

    print("Transformation complete")

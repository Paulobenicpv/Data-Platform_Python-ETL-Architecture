
import pandas as pd
import requests
import os

def extract_data():
    url = "https://api.sampleapis.com/futurama/characters"
    response = requests.get(url)
    data = response.json()
    df = pd.json_normalize(data)

    os.makedirs("data/bronze", exist_ok=True)
    df.to_csv("data/bronze/raw_data.csv", index=False)

    print("Extraction complete")

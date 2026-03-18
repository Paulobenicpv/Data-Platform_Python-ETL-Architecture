
from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data

def run_pipeline():
    extract_data()
    transform_data()
    load_data()

if __name__ == "__main__":
    run_pipeline()

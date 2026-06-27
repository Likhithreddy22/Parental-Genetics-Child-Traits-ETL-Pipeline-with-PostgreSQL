from src.extract import extract
from src.transform import transform
from src.load import load_tocsv ,load_todb

def run():

    df = extract()
    print("Data extracted")

    df = transform(df)
    print("Data Transformed")

    load_tocsv(df)
    print("Loaded to CSV")

    load_todb(df)
    print("Loaded to Database")

if __name__ == "__main__":
    run()


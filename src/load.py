
import pandas as pd
import psycopg2

def load_data():
    df = pd.read_csv("data/silver/clean_data.csv")

    conn = psycopg2.connect(
        host="localhost",
        database="datawarehouse",
        user="postgres",
        password="postgres"
    )

    cur = conn.cursor()

    for _, row in df.iterrows():
        cur.execute(
        "INSERT INTO characters(name, species) VALUES (%s,%s)",
        (row.get("name.first","unknown"), row.get("species","unknown"))
        )

    conn.commit()
    cur.close()
    conn.close()

    print("Load complete")

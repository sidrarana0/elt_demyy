from extract.fetch_all import extract_all
from extract.load.database import get_connection
from extract.load.load_to_sql import load_to_sql
import os
import sys
sys.path.append(os.path.dirname(__file__))
from extract.fetch_all import extract_all

def main():
    os.makedirs("data/raw", exist_ok=True)

    # Extract
    users_df, products_df, orders_df = extract_all()

    # Save CSVs
    users_df.to_csv("data/raw/users.csv", index=False)
    products_df.to_csv("data/raw/products.csv", index=False)
    orders_df.to_csv("data/raw/orders.csv", index=False)

    # Load into SQLite
    conn = get_connection()
    load_to_sql(users_df, products_df, orders_df, conn)
    conn.close()

    print("ETL completed: CSVs saved and loaded into SQLite.")

if __name__ == "__main__":
    main()

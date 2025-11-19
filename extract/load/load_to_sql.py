import pandas as pd

def load_to_sql(users, products, orders, conn):

    # Convert lists/dicts to strings for ALL DataFrames
    for df in [users, products, orders]:
        for col in df.columns:
            df[col] = df[col].apply(
                lambda x: str(x) if isinstance(x, (list, dict)) else x
            )

    # Now safe to load to SQL
    users.to_sql("Users", conn, if_exists="replace", index=False)
    products.to_sql("Products", conn, if_exists="replace", index=False)
    orders.to_sql("Orders", conn, if_exists="replace", index=False)

    print("Data successfully loaded into SQLite!")

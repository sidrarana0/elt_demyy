import pandas as pd
from .api_client import fetch_api

def extract_orders():
    data = fetch_api("carts")
    df = pd.json_normalize(data['carts'])
    return df

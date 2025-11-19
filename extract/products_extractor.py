import pandas as pd
from .api_client import fetch_api

def extract_products():
    data = fetch_api("products")
    df = pd.json_normalize(data['products'])
    return df

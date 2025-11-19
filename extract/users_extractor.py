import pandas as pd
from .api_client import fetch_api

def extract_users():
    data = fetch_api("users")
    df = pd.json_normalize(data['users'])
    return df

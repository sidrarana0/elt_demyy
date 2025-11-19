import requests

def fetch_api(endpoint: str):
    url = f"https://dummyjson.com/{endpoint}"
    resp = requests.get(url)
    resp.raise_for_status()
    return resp.json() 

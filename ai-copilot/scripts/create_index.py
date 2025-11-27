import os
import json
import requests
from dotenv import load_dotenv

load_dotenv("../.env")

SEARCH_ENDPOINT = os.getenv("AZURE_SEARCH_ENDPOINT")
SEARCH_API_KEY = os.getenv("AZURE_SEARCH_API_KEY")
INDEX_NAME = os.getenv("AZURE_SEARCH_INDEX")

headers = {
    "Content-Type": "application/json",
    "api-key": SEARCH_API_KEY
}

def create_index():
    with open("index.json", "r") as f:
        index_schema = json.load(f)

    url = f"{SEARCH_ENDPOINT}/indexes/{INDEX_NAME}?api-version=2024-07-01-preview"
    response = requests.put(url, headers=headers, data=json.dumps(index_schema))

    print("Status Code:", response.status_code)
    print("Response:", response.text)

if __name__ == "__main__":
    create_index()

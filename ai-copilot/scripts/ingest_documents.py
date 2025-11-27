import os
import uuid
import json
import requests
from dotenv import load_dotenv

load_dotenv("../.env")

# ===== ENV =====
AOAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AOAI_KEY = os.getenv("AZURE_OPENAI_API_KEY")
EMBED_MODEL = os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT")

SEARCH_ENDPOINT = os.getenv("AZURE_SEARCH_ENDPOINT")
SEARCH_KEY = os.getenv("AZURE_SEARCH_API_KEY")
INDEX_NAME = os.getenv("AZURE_SEARCH_INDEX")

def embed_text(text):
    url = f"{AOAI_ENDPOINT}/openai/deployments/{EMBED_MODEL}/embeddings?api-version=2024-07-01-preview"

    payload = {"input": text}

    headers = {
        "Content-Type": "application/json",
        "api-key": AOAI_KEY
    }

    response = requests.post(url, json=payload, headers=headers)
    embedding = response.json()["data"][0]["embedding"]
    return embedding

def upload_to_search(documents):
    upload_url = f"{SEARCH_ENDPOINT}/indexes/{INDEX_NAME}/docs/index?api-version=2024-07-01-preview"

    headers = {
        "Content-Type": "application/json",
        "api-key": SEARCH_KEY
    }

    payload = {
        "value": documents
    }

    response = requests.post(upload_url, headers=headers, json=payload)
    print("Upload Status:", response.status_code)
    print("Upload Response:", response.text)

def ingest_folder(folder_path):
    docs = []

    for fname in os.listdir(folder_path):
        path = os.path.join(folder_path, fname)

        if not fname.lower().endswith((".txt", ".md", ".json")):
            continue

        with open(path, "r", errors="ignore") as f:
            content = f.read().strip()

        embedding = embed_text(content)

        docs.append({
            "@search.action": "upload",
            "id": str(uuid.uuid4()),
            "filepath": fname,
            "content": content,
            "content_vector": embedding
        })

    upload_to_search(docs)

if __name__ == "__main__":
    ingest_folder("../data")

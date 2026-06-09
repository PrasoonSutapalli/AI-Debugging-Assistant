import json
import chromadb

client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_or_create_collection(
    name="debugging_assistant"
)

with open(
    "data/embedded_chunks.json",
    "r",
    encoding="utf-8"
) as f:
    data = json.load(f)

ids = []
documents = []
embeddings = []
metadatas = []

for item in data:

    ids.append(item["id"])

    documents.append(
        item["text"]
    )

    embeddings.append(
        item["embedding"]
    )

    metadatas.append(
        {
            "error_type":
            item["error_type"]
        }
    )

collection.add(
    ids=ids,
    documents=documents,
    embeddings=embeddings,
    metadatas=metadatas
)

print(
    f"Inserted {len(ids)} documents"
)
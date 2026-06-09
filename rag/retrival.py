import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

# Connect to ChromaDB
client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_collection(
    "debugging_assistant"
)

while True:

    query = input(
        "\nEnter Error (or 'exit'): "
    )

    if query.lower() == "exit":
        break

    # Generate query embedding
    query_embedding = model.encode(
        query
    ).tolist()

    # Search
    results = collection.query(
        query_embeddings=[
            query_embedding
        ],
        n_results=3
    )

    print("\nTop Matches:\n")

    for i, doc in enumerate(
        results["documents"][0],
        start=1
    ):

        print(f"\nResult {i}")
        print("-" * 50)
        print(doc[:1000])
        print("-" * 50)
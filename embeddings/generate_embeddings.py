import json
from sentence_transformers import SentenceTransformer

INPUT_FILE = "data/chunks.json"
OUTPUT_FILE = "data/embedded_chunks.json"

model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

with open(
    INPUT_FILE,
    "r",
    encoding="utf-8"
) as f:
    chunks = json.load(f)

embedded_data = []

for i, chunk in enumerate(chunks):

    embedding = model.encode(
        chunk["text"]
    ).tolist()

    embedded_data.append({
        "id": str(i),
        "text": chunk["text"],
        "error_type": chunk["error_type"],
        "embedding": embedding
    })

    if i % 100 == 0:
        print(f"Processed {i}")

with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        embedded_data,
        f
    )

print(
    f"Saved {len(embedded_data)} embeddings"
)
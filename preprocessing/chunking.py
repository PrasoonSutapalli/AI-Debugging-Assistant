import json
from langchain_text_splitters import RecursiveCharacterTextSplitter

INPUT_FILE = "data/cleaned_stackoverflow.json"
OUTPUT_FILE = "data/chunks.json"

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = []

for item in data:

    content = f"""
Error Type: {item.get('error_type', '')}

Title:
{item.get('title', '')}

Question:
{item.get('question', '')}

Answer:
{item.get('answer', '')}
"""

    split_docs = splitter.split_text(content)

    for chunk in split_docs:

        chunks.append(
            {
                "text": chunk,
                "error_type": item.get(
                    "error_type",
                    ""
                )
            }
        )

with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        chunks,
        f,
        ensure_ascii=False,
        indent=4
    )

print(f"Generated {len(chunks)} chunks")
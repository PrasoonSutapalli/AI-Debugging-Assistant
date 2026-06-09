import chromadb

from sentence_transformers import (
    SentenceTransformer
)

from generator import generate_answer
from reranker import rerank


print("Loading embedding model...")

embedding_model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

print("Connecting to ChromaDB...")

client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_collection(
    "debugging_assistant"
)

ERROR_TYPES = [
    "ModuleNotFoundError",
    "ImportError",
    "AttributeError",
    "TypeError",
    "KeyError",
    "ValueError",
    "IndexError",
    "NameError",
    "RuntimeError",
    "SyntaxError"
]

print("\nAI Debugging Assistant Ready")


while True:

    query = input(
        "\nEnter Error (or exit): "
    )

    if query.lower() == "exit":

        print("\nSession Ended")

        break

    print("\nSearching knowledge base...")

    query_embedding = embedding_model.encode(
        query,
        normalize_embeddings=True
    ).tolist()

    error_type = None

    for err in ERROR_TYPES:

        if err in query:

            error_type = err

            break

    if error_type:

        results = collection.query(
            query_embeddings=[
                query_embedding
            ],
            n_results=30,
            where={
                "error_type":
                error_type
            }
        )

    else:

        results = collection.query(
            query_embeddings=[
                query_embedding
            ],
            n_results=30
        )

    retrieved_docs = (
        results["documents"][0]
    )

    print(
        f"\nRetrieved {len(retrieved_docs)} chunks"
    )

    print(
        "\nApplying Cross-Encoder Reranking..."
    )

    top_docs = rerank(
        query,
        retrieved_docs,
        top_k=5
    )

    retrieved_context = "\n\n".join(
        top_docs
    )

    print(
        "\nGenerating answer..."
    )

    answer = generate_answer(
        query,
        retrieved_context
    )

    print("\n" + "=" * 100)
    print("AI DEBUGGING ASSISTANT")
    print("=" * 100)

    print("\nQUERY:")
    print(query)

    print("\n" + "-" * 100)

    print("\nRETRIEVED SOURCES:")

    for i, doc in enumerate(
        top_docs,
        start=1
    ):

        lines = doc.split("\n")

        title = "Unknown Source"

        for idx, line in enumerate(
            lines
        ):

            if (
                line.strip() == "Title:"
                and idx + 1 < len(lines)
            ):

                title = (
                    lines[idx + 1]
                )

                break

        print(
            f"{i}. {title}"
        )

    print("\n" + "-" * 100)

    print("\nAI ANALYSIS\n")

    print(answer)

    print("=" * 100)
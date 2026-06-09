import chromadb

from sentence_transformers import SentenceTransformer

from rag.generator import generate_answer
from rag.reranker import rerank


embedding_model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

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


def debug_error(query):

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
                "error_type": error_type
            }
        )

    else:

        results = collection.query(
            query_embeddings=[
                query_embedding
            ],
            n_results=30
        )

    docs = results["documents"][0]

    top_docs = rerank(
        query,
        docs,
        top_k=5
    )

    context = "\n\n".join(
        top_docs
    )

    answer = generate_answer(
        query,
        context
    )

    return {
        "query": query,
        "sources": len(top_docs),
        "answer": answer
    }
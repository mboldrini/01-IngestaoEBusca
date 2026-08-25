import os
import sys

from dotenv import load_dotenv
from langchain_postgres import PGVector

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://postgres:postgres@localhost:5432/vectordb",
)
COLLECTION_NAME = "documents"
PROVIDER = os.getenv("PROVIDER", "openai").lower()


def get_embeddings():
    if PROVIDER == "gemini":
        from langchain_google_genai import GoogleGenerativeAIEmbeddings

        return GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    from langchain_openai import OpenAIEmbeddings

    return OpenAIEmbeddings(model="text-embedding-3-small")


def get_vectorstore():
    return PGVector(
        embeddings=get_embeddings(),
        collection_name=COLLECTION_NAME,
        connection=DATABASE_URL,
        use_jsonb=True,
    )


def search(query: str, k: int = 10):
    return get_vectorstore().similarity_search_with_score(query, k=k)


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else input("Query: ")
    results = search(query)
    for doc, score in results:
        print(f"[Score: {score:.4f}] {doc.page_content[:300]}\n")

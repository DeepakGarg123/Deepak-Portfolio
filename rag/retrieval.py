
from pathlib import Path

from langchain_community.embeddings.fastembed import FastEmbedEmbeddings
from langchain_community.vectorstores import FAISS


# 1. Define paths
BASE_DIR = Path(__file__).resolve().parent
FAISS_DIRECTORY = BASE_DIR / "faiss_index"


# 2. Embedding model
MODEL_NAME = "BAAI/bge-small-en-v1.5"


def load_embedding_model():
    """Load the same FastEmbed model used during ingestion."""

    embeddings = FastEmbedEmbeddings(
        model_name=MODEL_NAME,
        max_length=512,
    )

    print("FastEmbed model loaded successfully!")
    return embeddings


def load_vector_database(embeddings):
    """Load the previously created FAISS database."""

    if not FAISS_DIRECTORY.exists():
        raise FileNotFoundError(
            "FAISS database not found. Run ingest.py first."
        )

    vector_store = FAISS.load_local(
        str(FAISS_DIRECTORY),
        embeddings,
        allow_dangerous_deserialization=True,
    )

    print("FAISS database loaded successfully.")

    return vector_store


def retrieve_documents(vector_store, question, k=3):
    """Find the most relevant chunks for a user question."""

    results = vector_store.similarity_search_with_score(
        question,
        k=k,
    )

    return results


def display_results(results):
    """Display retrieved chunks and their metadata."""

    if not results:
        print("No relevant documents found.")
        return

    print("\n========== RETRIEVED RESULTS ==========\n")

    for index, (document, score) in enumerate(results, start=1):

        print(f"Result {index}")
        print(f"Distance score: {score:.4f}")
        print(f"Metadata: {document.metadata}")

        print("\nContent:")
        print(document.page_content)

        print("\n" + "-" * 60)



def main():

    print("\nPortfolio RAG Retrieval System\n", flush=True)

    print("STEP 1: Loading embedding model...", flush=True)
    embeddings = load_embedding_model()
    print("STEP 1 COMPLETED", flush=True)

    print("STEP 2: Loading FAISS database...", flush=True)
    vector_store = load_vector_database(embeddings)
    print("STEP 2 COMPLETED", flush=True)

    print(f"Indexed chunks: {vector_store.index.ntotal}", flush=True)

    while True:

        question = input(
            "\nAsk a question about Deepak (or type 'exit'): "
        ).strip()

        if question.lower() == "exit":
            print("Closing retrieval system.")
            break

        if not question:
            print("Please enter a question.")
            continue

        results = retrieve_documents(
            vector_store,
            question,
            k=3,
        )

        display_results(results)


if __name__ == "__main__":
    main()

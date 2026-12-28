from collections import Counter
import re
from pathlib import Path

import fastembed
from langchain_community.embeddings import FastEmbedEmbeddings

from langchain_community.vectorstores import FAISS
from rank_bm25 import BM25Okapi

from rag.llm import generate_rag_response

# 1. Define paths
BASE_DIR = Path(__file__).resolve().parent
FAISS_DIRECTORY = BASE_DIR / "faiss_index"


# 2. Embedding model
MODEL_NAME = "BAAI/bge-small-en-v1.5"
RETRIEVAL_CANDIDATES = 12
RRF_RANK_CONSTANT = 60
EXCLUDED_SECTIONS = {
    "Global instructions for the portfolio AI assistant",
    "Suggested visitor questions",
    "Response examples",
}
STOP_WORDS = {
    "a", "an", "and", "are", "about", "can", "could", "did", "do", "does",
    "for", "from", "he", "her", "his", "how", "i", "in", "is", "it", "me",
    "of", "on", "please", "tell", "that", "the", "their", "them", "they",
    "to", "was", "were", "what", "when", "where", "which", "who", "why",
    "with", "you",
}


def _tokenize(text):
    """Normalize text for keyword retrieval while retaining numbers and acronyms."""

    return [
        token
        for token in re.findall(r"[a-z0-9]+", text.lower())
        if token not in STOP_WORDS and (len(token) > 1 or token.isdigit())
    ]


def _is_searchable(document):
    """Keep factual content in the search corpus, not prompt examples or instructions."""

    subsection = document.metadata.get("subsection")
    return subsection is not None and subsection not in EXCLUDED_SECTIONS


def build_keyword_index(vector_store):
    """Build a BM25 index over the factual documents already stored in FAISS."""

    documents = [
        document
        for document in vector_store.docstore._dict.values()
        if _is_searchable(document)
    ]
    if not documents:
        raise ValueError("The vector database contains no searchable documents.")

    tokenized_documents = [
        _tokenize(document.page_content) for document in documents
    ]
    document_frequency = Counter(
        token
        for document_tokens in tokenized_documents
        for token in set(document_tokens)
    )

    return (
        documents,
        BM25Okapi(tokenized_documents),
        document_frequency,
    )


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


def retrieve_documents(vector_store, question, k=5, keyword_index=None):
    """Fuse semantic and keyword rankings with reciprocal rank fusion."""

    if k < 1:
        raise ValueError("k must be at least 1.")

    if keyword_index is None:
        keyword_index = build_keyword_index(vector_store)

    keyword_documents, bm25, document_frequency = keyword_index
    candidate_count = min(RETRIEVAL_CANDIDATES, vector_store.index.ntotal)
    semantic_results = vector_store.similarity_search_with_score(
        question,
        k=candidate_count,
    )

    fused_scores = {}
    documents_by_id = {}

    for rank, (document, _) in enumerate(semantic_results, start=1):
        if not _is_searchable(document):
            continue
        document_id = id(document)
        documents_by_id[document_id] = document
        fused_scores[document_id] = fused_scores.get(document_id, 0.0) + (
            1.0 / (RRF_RANK_CONSTANT + rank)
        )

    query_tokens = [
        token
        for token in _tokenize(question)
        if document_frequency[token] <= len(keyword_documents) / 2
    ]
    if query_tokens:
        keyword_scores = bm25.get_scores(query_tokens)
        keyword_ranks = sorted(
            (
                index
                for index, score in enumerate(keyword_scores)
                if score > 0
            ),
            key=lambda index: keyword_scores[index],
            reverse=True,
        )[:RETRIEVAL_CANDIDATES]

        for rank, index in enumerate(keyword_ranks, start=1):
            document = keyword_documents[index]
            document_id = id(document)
            documents_by_id[document_id] = document
            fused_scores[document_id] = fused_scores.get(document_id, 0.0) + (
                1.0 / (RRF_RANK_CONSTANT + rank)
            )

    ranked_results = sorted(
        fused_scores,
        key=fused_scores.__getitem__,
        reverse=True,
    )[:k]

    return [
        (documents_by_id[document_id], fused_scores[document_id])
        for document_id in ranked_results
    ]


def display_results(results):
    """Display retrieved chunks and their metadata."""

    if not results:
        print("No relevant documents found.")
        return

    print("\n========== RETRIEVED RESULTS ==========\n")

    for index, (document, score) in enumerate(results, start=1):

        print(f"Result {index}")
        print(f"RRF score (higher is better): {score:.4f}")
        print(f"Metadata: {document.metadata}")

        print("\nContent:")
        print(document.page_content)

        print("\n" + "-" * 60)


def build_context(results):
    """Combine retrieved document chunks into one context string."""

    context_parts = []

    for rank, (document, score) in enumerate(results, start=1):
        subsection = document.metadata.get(
            "subsection", "Unknown section"
        )

        context_parts.append(
            f"[Source {rank}: {subsection}]\n"
            f"{document.page_content}"
        )

    return "\n\n".join(context_parts)


def main():

    print("\nPortfolio RAG Retrieval System\n", flush=True)

    print("STEP 1: Loading embedding model...", flush=True)
    embeddings = load_embedding_model()
    print("STEP 1 COMPLETED", flush=True)

    print("STEP 2: Loading FAISS database...", flush=True)
    vector_store = load_vector_database(embeddings)
    keyword_index = build_keyword_index(vector_store)
    print("\n========== EDUCATION CHUNK CHECK ==========\n")

    for doc in vector_store.docstore._dict.values():
        if doc.metadata.get("subsection") == "4. Education":
            print("Metadata:", doc.metadata)
            print("\nContent:")
            print(doc.page_content)
            print("\n" + "=" * 50)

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
            k=5,
            keyword_index=keyword_index,
        )

        display_results(results)

        if not results:
            continue

        context = build_context(results)

        print("\n========== GENERATING ANSWER ==========\n")

        answer = generate_rag_response(question, context)

        print("========== FINAL ANSWER ==========\n")
        print(answer)


if __name__ == "__main__":
    main()
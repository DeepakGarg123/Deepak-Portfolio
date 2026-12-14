
from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
)
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parent

KNOWLEDGE_BASE = BASE_DIR / "portfolio_knowledge_base.md"
FAISS_DIRECTORY = BASE_DIR / "faiss_index"


# 2. Configure embedding model
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def load_knowledge_base():
    """Read the portfolio Markdown knowledge base."""

    if not KNOWLEDGE_BASE.exists():
        raise FileNotFoundError(
            f"Knowledge base not found: {KNOWLEDGE_BASE}"
        )

    markdown_text = KNOWLEDGE_BASE.read_text(encoding="utf-8")

    print("Knowledge base loaded successfully.")

    return markdown_text


def create_chunks(markdown_text):
    """Split Markdown into meaningful, section-aware chunks."""

    headers_to_split_on = [
        ("#", "main_section"),
        ("##", "subsection"),
        ("###", "topic"),
        ("####", "subtopic"),
    ]

    markdown_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=headers_to_split_on,
        strip_headers=False,
    )

    sections = markdown_splitter.split_text(markdown_text)

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=100,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    chunks = text_splitter.split_documents(sections)

    # Add source and unique chunk ID to metadata
    for index, chunk in enumerate(chunks):
        chunk.metadata["source"] = KNOWLEDGE_BASE.name
        chunk.metadata["chunk_id"] = index

    print(f"Total sections: {len(sections)}")
    print(f"Total chunks created: {len(chunks)}")

    return chunks


def create_embeddings():
    """Initialize the Hugging Face embedding model."""

    embeddings = HuggingFaceEmbeddings(
        model_name=MODEL_NAME,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )

    print("Embedding model initialized.")

    return embeddings


def build_vector_database(chunks, embeddings):
    """Convert chunks into vectors and save them in FAISS."""

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings,
    )

    vector_store.save_local(str(FAISS_DIRECTORY))

    print(f"FAISS database saved at: {FAISS_DIRECTORY}")

    return vector_store


def main():

    print("\nStarting portfolio RAG ingestion...\n")

    markdown_text = load_knowledge_base()

    chunks = create_chunks(markdown_text)

    embeddings = create_embeddings()

    vector_store = build_vector_database(
        chunks,
        embeddings,
    )

    print("\nIngestion completed successfully!")
    print(f"Total indexed documents: {vector_store.index.ntotal}")


if __name__ == "__main__":
    main()

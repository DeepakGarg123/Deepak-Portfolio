
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from rag.retrieval import (
    load_embedding_model,
    load_vector_database,
    build_keyword_index,
    retrieve_documents,
    build_context,
)

# ---------------------------------
# 1. Initialize FastAPI
# ---------------------------------

app = FastAPI(
    title="Deepak Portfolio AI Assistant",
    description="RAG-powered portfolio chatbot API",
    version="1.0.0"
)

# ---------------------------------
# 2. Configure CORS
# ---------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://deepak-portfolio-blue-eight.vercel.app",
        "http://127.0.0.1:5500",
        "http://localhost:5500",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


# ---------------------------------
# 3. Request Model
# ---------------------------------

class ChatRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=1000
    )

# ---------------------------------
# 4. Load RAG Components
# ---------------------------------

embeddings = None
vector_store = None
keyword_index = None


@app.on_event("startup")
def initialize_rag():
    global embeddings, vector_store, keyword_index

    embeddings = load_embedding_model()

    vector_store = load_vector_database(embeddings)

    keyword_index = build_keyword_index(vector_store)

    print("RAG pipeline initialized successfully!")


# ---------------------------------
# 5. Home Endpoint
# ---------------------------------

@app.get("/")
def home():
    return {
        "message": "Deepak Portfolio AI Assistant API is running!"
    }


# ---------------------------------
# 6. Health Check Endpoint
# ---------------------------------

@app.get("/health")
def health_check():
    return {
        "status": "healthy" if vector_store is not None else "initializing",
        "rag_loaded": vector_store is not None
    }


# ---------------------------------
# 7. Chat Endpoint
# ---------------------------------

@app.post("/chat")
def chat(request: ChatRequest):

    if vector_store is None or keyword_index is None:
        raise HTTPException(
            status_code=503,
            detail="RAG pipeline is not initialized."
        )

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        # Retrieve relevant documents
        results = retrieve_documents(
            vector_store,
            question,
            k=5,
            keyword_index=keyword_index
        )

        if not results:
            return {
                "question": question,
                "answer": "I couldn't find relevant information in Deepak's portfolio knowledge base.",
                "sources": []
            }

        # Build context
        context = build_context(results)

        # Generate answer using Gemini
        from rag.llm import generate_rag_response

        answer = generate_rag_response(
            question,
            context
        )

        # Extract source information
        sources = [
            {
                "section": document.metadata.get(
                    "subsection", "Unknown"
                ),
                "content": document.page_content
            }
            for document, score in results
        ]

        return {
            "question": question,
            "answer": answer,
            "sources": sources
        }

    except Exception as error:
        print(f"Chat endpoint error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Something went wrong while generating the answer."
        )

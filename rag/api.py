
from fastapi import FastAPI

app = FastAPI(
    title="Deepak Portfolio AI Assistant",
    description="API for Deepak's RAG-powered portfolio chatbot",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Deepak Portfolio AI Assistant API is running!"
    }

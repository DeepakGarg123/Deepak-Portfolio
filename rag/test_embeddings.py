
from langchain_huggingface import HuggingFaceEmbeddings

print("Starting embedding test...", flush=True)

model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True},
)

print("Model initialized successfully!", flush=True)

vector = model.embed_query("Tell me about Deepak's RAG project.")

print("Embedding generated successfully!")
print("Vector dimensions:", len(vector))
print("First 5 values:", vector[:5])

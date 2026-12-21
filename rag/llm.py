
import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_PATH)

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("Groq API key not found.")

# Initialize Groq client
client = Groq(api_key=API_KEY)

MODEL_NAME = "openai/gpt-oss-20b"


def generate_response(prompt):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=1500
    )

    return response.choices[0].message.content


def generate_rag_response(question, context):

    prompt = f"""
You are Deepak's Portfolio AI Assistant.

Answer the user's question using ONLY the
information provided in the context.

If the answer is not available in the context,
clearly say that you don't have that information.

Do not invent or assume any personal details.

Context:
{context}

User Question:
{question}

Answer:
"""

    return generate_response(prompt)

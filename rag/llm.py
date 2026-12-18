import os

from dotenv import load_dotenv
from google import genai


# Load environment variables
load_dotenv()

# Get Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found.")

# Create Gemini client
client = genai.Client(api_key=API_KEY)


def generate_response(prompt):

    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=prompt
    )

    return response.text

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
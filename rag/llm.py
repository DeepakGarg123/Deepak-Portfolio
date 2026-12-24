
import os
import logging
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from groq import Groq

# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_PATH)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# Initialize Gemini client
gemini_client = (
    genai.Client(api_key=GEMINI_API_KEY)
    if GEMINI_API_KEY else None
)

# Initialize Groq client
groq_client = (
    Groq(api_key=GROQ_API_KEY)
    if GROQ_API_KEY else None
)

# Gemini models in fallback order
GEMINI_MODELS = [
    "gemini-4-hydrogen",
    "gemini-3.8-flash",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite"
]

# Groq fallback model
GROQ_MODEL = "openai/gpt-oss-20b"


def generate_with_gemini(prompt):

    if not gemini_client:
        logger.warning("Gemini API key is missing.")
        return None

    for model in GEMINI_MODELS:

        try:
            logger.info("Trying Gemini model: %s", model)

            response = gemini_client.models.generate_content(
                model=model,
                contents=prompt
            )

            answer = response.text

            if answer and answer.strip():
                logger.info("Gemini succeeded with: %s", model)
                return answer

            logger.warning(
                "Gemini returned an empty response: %s", model
            )

        except Exception:
            logger.exception("Gemini model failed: %s", model)

    return None


def generate_with_groq(prompt):

    if not groq_client:
        logger.error("Groq API key is missing.")
        return None

    try:
        logger.info("Switching to Groq fallback.")

        response = groq_client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3,
            max_tokens=1500
        )

        answer = response.choices[0].message.content

        if answer and answer.strip():
            logger.info("Groq fallback succeeded.")
            return answer

        logger.error("Groq returned an empty response.")

    except Exception:
        logger.exception("Groq fallback failed.")

    return None


def generate_response(prompt):

    # First try all Gemini models
    answer = generate_with_gemini(prompt)

    if answer:
        return answer

    # If all Gemini models fail, try Groq
    logger.warning(
        "All Gemini models failed. Switching to Groq."
    )

    answer = generate_with_groq(prompt)

    if answer:
        return answer

    # Both providers failed
    logger.error("All LLM providers failed.")

    return (
        "I'm sorry, my AI assistant is temporarily unavailable. "
        "Please try again in a few moments."
    )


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

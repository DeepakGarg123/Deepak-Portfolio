from llm import generate_rag_response

question = "What is Deepak's CGPA in BCA?"

context = """
Deepak completed his BCA coursework and examinations
at CGC University, Jhanjeri, Punjab.

His CGPA is 7.49 / 10.
His degree certificate is pending.
"""

answer = generate_rag_response(question, context)

print("\n========== GEMINI RAG RESPONSE ==========")
print(answer)
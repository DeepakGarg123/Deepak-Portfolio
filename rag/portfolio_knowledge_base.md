# Deepak Garg — Portfolio Knowledge Base

## 1. Personal Profile

**Name:** Deepak Garg

**Location:** Dhuri, Punjab, India

**Career Level:** Fresher / Entry-Level

**Professional Experience:** No prior full-time corporate employment. Practical experience comes from training, independent learning, and project development.

**Career Objective:** Entry-level Generative AI Developer focused on developing applications powered by Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and AI agents.

**Target Job Roles:**

- Generative AI Developer
- Junior Generative AI Engineer
- LLM Application Developer
- Junior LLM Engineer
- RAG Application Developer
- AI Agent Developer

**Work Preferences:** Open to onsite, hybrid, and remote opportunities.

**Professional Summary:**

Deepak Garg is an entry-level Generative AI Developer with a Bachelor of Computer Applications background and practical training in Generative AI application development. He has worked on Hybrid RAG systems, document intelligence, LLM-powered applications, and AI agents. His interests include LLM integration, semantic search, hybrid information retrieval, prompt engineering, and building practical AI applications.

---

## 2. Projects

### Project 1: Hybrid RAG Document Assistant

**Project Name:** Hybrid RAG Document Assistant

**Deployment Status:** Deployed on Streamlit Community Cloud.

**Live Demo:** [https://hybrid-rag-document-assistant.streamlit.app/](https://hybrid-rag-document-assistant.streamlit.app/)

**GitHub Repository:** [https://github.com/DeepakGarg123/Intelligent_ai_research_agent](https://github.com/DeepakGarg123/Intelligent_ai_research_agent)

**Project Description:**

Hybrid RAG Document Assistant is a document question-answering application. Users can upload documents in different formats and ask questions about their content. The application retrieves relevant information and uses an LLM to generate context-grounded answers.

**Problem Solved:**

Traditional document search can struggle to understand semantic meaning or retrieve exact keywords. This application combines semantic search and keyword-based retrieval to improve document retrieval.

**Supported Document Formats:**

- PDF
- DOCX
- PPTX
- XLSX
- CSV
- TXT
- Markdown (MD)

**Technology Stack:**

- Python
- Streamlit
- LangChain
- FAISS
- BM25
- Reciprocal Rank Fusion (RRF)
- FastEmbed
- BAAI/bge-small-en-v1.5
- PyMuPDF
- Groq API
- Google Gemini API

**Embedding Model:**

The current embedding model is `BAAI/bge-small-en-v1.5`, implemented through FastEmbed.

The project initially experimented with `sentence-transformers/all-MiniLM-L6-v2`, but switched to `BAAI/bge-small-en-v1.5` because of embedding model loading issues.

**Architecture and Workflow:**

1. Document ingestion: Users upload supported documents.
2. Text extraction: Document loaders and PyMuPDF extract document text.
3. Text chunking: Extracted text is divided into smaller chunks.
4. Embedding generation: FastEmbed with BAAI/bge-small-en-v1.5 converts text chunks into vector embeddings.
5. Vector storage: FAISS stores the embeddings for semantic retrieval.
6. Keyword retrieval: BM25 retrieves documents based on exact keywords and terms.
7. Hybrid retrieval: FAISS and BM25 results are combined.
8. Re-ranking: Reciprocal Rank Fusion (RRF) merges retrieval rankings.
9. Full-document search: An additional retrieval option supports broader document-level questions.
10. LLM generation: Retrieved information is supplied to an LLM to generate an answer grounded in document content.

**Important Engineering Concepts:**

- FAISS performs semantic vector similarity search.
- BM25 performs keyword-based retrieval.
- RRF combines dense and sparse retrieval rankings.
- FastEmbed generates text embeddings.
- PyMuPDF supports PDF text extraction.
- Streamlit provides the interactive application interface.

**LLM Integration:**

The project includes Groq API and Google Gemini API integrations. The current verified portfolio information does not establish an automatic fallback implementation for this particular project.

---

### Project 2: Social Media Agent — Instagram Analyzer

**Project Name:** Social Media Agent / Instagram Growth Studio

**Deployment Status:** Deployed on Streamlit Community Cloud.

**Live Demo:** [https://instagram-growth.streamlit.app/](https://instagram-growth.streamlit.app/)

**GitHub Repository:** [https://github.com/DeepakGarg123/Social-media-report-1-](https://github.com/DeepakGarg123/Social-media-report-1-)

**Project Description:**

Social Media Agent is an AI-powered Instagram profile analysis application. It analyzes public Instagram profile information and generates content insights and growth recommendations.

**Problem Solved:**

Manually reviewing Instagram profiles, understanding content performance, and developing improvement strategies can be time-consuming. The application automates profile analysis and recommendation generation.

**Technology Stack:**

- Python
- Streamlit
- Apify API
- Instagram Scraper
- Instagram Profile Scraper
- Groq API
- Google Gemini API
- RAG workflow

**Architecture and Workflow:**

1. User submits an Instagram profile URL.
2. Apify Instagram Scraper and Instagram Profile Scraper collect publicly available profile and post information.
3. Extracted information is processed to create useful context.
4. The RAG workflow uses profile and content information to ground the analysis.
5. The LLM generates profile insights and content recommendations.
6. Streamlit displays the analysis and recommendations.

**Engineering Decisions:**

- Apify is used for public Instagram data extraction instead of implementing Instagram Graph API OAuth integration.
- RAG helps ground recommendations in the collected profile and post information.
- Groq is used as the primary LLM provider.
- Google Gemini is integrated as a fallback provider.

**Important:** The application analyzes publicly available profile information. It does not claim access to private Instagram account data.

---

### Project 3: Deepak Portfolio AI Assistant

**Project Name:** Deepak Portfolio AI Assistant

**Project Type:** Personal Portfolio Question-Answering Assistant.

**Project Description:**

An AI-powered assistant integrated into Deepak's personal portfolio website. It answers questions about Deepak's education, skills, projects, training, and career profile using information from a portfolio knowledge base.

**Technology Stack:**

- Python
- FastAPI
- RAG
- FastEmbed
- BAAI/bge-small-en-v1.5
- FAISS
- BM25
- Reciprocal Rank Fusion (RRF)
- Groq API
- Google Gemini API
- HTML
- CSS
- JavaScript

**Architecture:**

1. Portfolio information is maintained in a structured Markdown knowledge base.
2. The ingestion pipeline processes and chunks the knowledge base.
3. FastEmbed generates embeddings using BAAI/bge-small-en-v1.5.
4. FAISS and BM25 support hybrid retrieval.
5. RRF combines the retrieval rankings.
6. The retrieved context and user question are passed to the LLM.
7. FastAPI exposes the question-answering endpoint.
8. JavaScript connects the website chatbot to the FastAPI backend.

**LLM Reliability Improvements:**

Groq is currently integrated and working. A multi-model Gemini-first fallback chain with Groq as the final fallback is being implemented and must not be described as completed until tested successfully.

---

## 3. Technical Skills

### A. Skills Implemented in Projects

These technologies have been used in practical project development:

- Python
- Generative AI application development
- Large Language Model (LLM) API integration
- Retrieval-Augmented Generation (RAG)
- Hybrid Retrieval
- FAISS vector search
- BM25 keyword retrieval
- Reciprocal Rank Fusion (RRF)
- Text embeddings
- FastEmbed
- BAAI/bge-small-en-v1.5
- LangChain
- Streamlit
- FastAPI
- Groq API
- Google Gemini API
- Apify API
- PyMuPDF
- Git and GitHub
- HTML, CSS, JavaScript fundamentals

### B. Practised Skills and Foundational Knowledge

- Python functions
- Python Object-Oriented Programming fundamentals
- NumPy
- Pandas
- Matplotlib
- Scikit-learn fundamentals
- Basic FastAPI endpoint creation
- Prompt Engineering
- Hugging Face
- Machine Learning fundamentals

### C. Studied and Conceptual Knowledge

- Generative AI fundamentals
- Large Language Model concepts
- LLM application architecture
- Agentic AI fundamentals
- AI agents
- Tool Calling
- Embeddings and semantic search
- RAG architecture
- Dense and sparse retrieval
- Hybrid search
- Model API integration

### D. Not Yet Studied or Not Yet Practised

- LangGraph
- Advanced SQL
- Power BI
- Advanced production database administration

Do not claim professional-level expertise in technologies that have only been studied or practised at a foundational level.

---

## 4. Education

### Bachelor of Computer Applications (BCA)

**University:** CGC University, Jhanjeri, Punjab

**Duration:** 2023–2026

**CGPA:** 7.49 / 10

**Status:** Coursework and examinations completed. Degree certificate pending issuance.

### Class XII

**School:** Robin Model Senior Secondary School, Dhuri

**Board:** PSEB

**Academic Year:** 2022–2023

**Percentage:** 83%

### Class X

**School:** Robin Model Senior Secondary School, Dhuri

**Board:** PSEB

**Academic Year:** 2021–2022

**Percentage:** 89%

---

## 5. Professional Training

### Generative AI Training

**Institute:** NetSquare Softwares, Mohali

**Duration:** Six months, July–December 2026

**Training Areas:**

- Python programming
- Python libraries
- Object-Oriented Programming
- Machine Learning fundamentals
- Generative AI
- Large Language Models
- Hugging Face
- LLM API integration
- Retrieval-Augmented Generation
- AI Agents
- Agentic AI
- Tool Calling

### Python and AI/ML Training

**Institute:** ThinkNEXT Technologies, Mohali

**Duration:** 45 days, June–July 2025

**Training Areas:**

- Python programming
- NumPy
- Pandas
- Matplotlib
- Machine Learning fundamentals

---

## 6. Career Preferences

Deepak is looking for fresher and entry-level opportunities focused on Generative AI application development.

**Preferred Positions:**

- Generative AI Developer
- Junior Generative AI Engineer
- LLM Application Developer
- Junior LLM Engineer
- RAG Application Developer
- AI Agent Developer

**Work Arrangement:** Onsite preferred; hybrid and remote opportunities are also acceptable.

**Experience Level:** Fresher / Entry-level.

**Career Focus:** Generative AI, LLM-powered applications, RAG systems, and AI agents.

---

## 7. Contact Information

**Email:** [dgarg5080@gmail.com](mailto\:dgarg5080@gmail.com)

**Phone:** +91-8264271283

**LinkedIn:** [https://linkedin.com/in/deepak45ab](https://linkedin.com/in/deepak45ab)

**GitHub:** [https://github.com/DeepakGarg123](https://github.com/DeepakGarg123)

**Medium:** [https://medium.com/@deepaknetsquare](https://medium.com/@deepaknetsquare)

**Portfolio:** Deepak's personal portfolio website.

---

## 8. Instructions for the Portfolio AI Assistant

When answering questions about Deepak:

1. Use only facts present in the retrieved knowledge base.
2. Do not invent employment history, qualifications, project features, or technical skills.
3. Clearly distinguish implemented skills from foundational and conceptual knowledge.
4. Describe Deepak as a fresher / entry-level Generative AI Developer.
5. Do not claim that the BCA degree certificate has been issued.
6. Use the CGPA exactly as 7.49 / 10.
7. Distinguish the three projects and their individual architectures.
8. State that Hybrid RAG Document Assistant is deployed on Streamlit Community Cloud.
9. Use the correct current embedding model: BAAI/bge-small-en-v1.5 through FastEmbed.
10. Do not claim that the Portfolio AI Assistant's Gemini multi-model fallback is operational until it has been successfully tested.
11. Keep answers clear, professional, concise, and easy for recruiters to understand.
12. If information is missing, clearly state that the information is not available in the knowledge base.

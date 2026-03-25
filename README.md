# 📄 RAG Document Q&A System

An AI-powered application that lets you upload any PDF and ask questions about its content using Retrieval Augmented Generation (RAG).

## 🎯 What is this project?

Most AI chatbots answer from general knowledge. This app is different — it reads YOUR specific document and answers questions only from that document. This is called RAG (Retrieval Augmented Generation) and is one of the most in-demand patterns in production AI systems today.

## 🏗️ How it works

PDF Upload → Text Extraction → Chunking → Embeddings → Vector Storage → Question → Retrieval → LLM Answer

1. **Upload** — User uploads a PDF document
2. **Chunk** — Document is split into small overlapping pieces
3. **Embed** — Each chunk is converted into numbers (vectors) that capture meaning
4. **Store** — Vectors are stored in ChromaDB (a vector database)
5. **Search** — When a question is asked, the most relevant chunks are retrieved
6. **Answer** — Retrieved chunks + question are sent to GPT to generate an answer

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core programming language |
| LangChain | RAG pipeline orchestration |
| OpenAI GPT-3.5 | Language model for answering |
| ChromaDB | Vector database for storing embeddings |
| Streamlit | Web interface |
| Docker | Containerization |

## 🚀 How to run locally

### Prerequisites
- Python 3.11+
- OpenAI API key

### Steps

1. Clone the repository
git clone https://github.com/sathvikajaina01/rag-document-qa.git
cd rag-document-qa

2. Create virtual environment
python -m venv venv
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Create .env file and add your OpenAI API key
OPENAI_API_KEY=your_key_here

5. Run the app
streamlit run app.py

6. Open browser at http://localhost:8501

## 💡 Example Questions to Ask

- "What is the main topic of this document?"
- "Summarize the key findings"
- "What does the author say about X?"
- "What are the conclusions?"

## 📁 Project Structure

rag-document-qa/
│
├── app.py              # Streamlit web interface
├── rag_pipeline.py     # Core RAG logic
├── requirements.txt    # Python dependencies
├── Dockerfile          # Docker configuration
├── .env                # API keys (not uploaded to GitHub)
└── README.md           # Project documentation

## 🧠 Key Concepts Demonstrated

- **RAG (Retrieval Augmented Generation)** — Grounding LLM responses in specific documents
- **Vector Embeddings** — Converting text to numerical representations for semantic search
- **Vector Database** — Efficient similarity search using ChromaDB
- **LLM Integration** — Using OpenAI API for intelligent answer generation
- **Prompt Engineering** — Designing prompts that keep answers grounded in context

## 👩‍💻 Author
Sathvika Jaina — MS Computer Science
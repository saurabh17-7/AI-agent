
# AI Agent — Intelligent AI Assistant

An intelligent AI-powered assistant built using Google Gemini,
LangChain, Python, and Streamlit. The application combines
automated tool calling, web search, document analysis,
and persistent conversational memory in a modern interface.

## Live Demo

[Launch AI Agent](https://saurabh-ai-agent.streamlit.app)

## Features

- Intelligent AI conversations powered by Google Gemini.
- Automatic tool selection using LangChain.
- Real-time web search with source references.
- Mathematical calculations.
- Current date and time retrieval.
- PDF upload and document analysis.
- Retrieval-Augmented Generation (RAG).
- Semantic search using vector embeddings.
- SQLite-based persistent conversational memory.
- Interactive suggested prompts.
- Modern dark-themed user interface.
- Cloud deployment using Streamlit Community Cloud.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Google Gemini | Large Language Model |
| LangChain | AI orchestration and tool calling |
| Streamlit | Interactive web interface |
| SQLite | Persistent chat storage |
| RAG | Document-based question answering |
| Google Embeddings | Text vectorization |
| InMemoryVectorStore | Semantic search |
| PyPDF | PDF text extraction |
| DDGS | Internet search |
| Git & GitHub | Version control |
| Streamlit Cloud | Application deployment |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> C[LangChain AI Agent]
    C <--> D[Google Gemini]
    C --> E[Tool Selection]
    E --> F[Web Search]
    E --> G[Calculator]
    E --> H[Date and Time]
    E --> I[Document Search]
    I --> J[Vector Store]
    B --> K[SQLite Database]
    L[Uploaded PDF] --> M[Text Extraction]
    M --> N[Text Chunking]
    N --> O[Google Embeddings]
    O --> J
    C --> P[Generated Response]
    P --> B
```

## RAG Pipeline

The application uses Retrieval-Augmented Generation
to answer questions based on uploaded PDF documents.

1. Upload a PDF document.
2. Extract text using PyPDF.
3. Divide text into smaller overlapping chunks.
4. Generate embeddings using Google's embedding model.
5. Store embeddings in an in-memory vector store.
6. Retrieve relevant chunks using similarity search.
7. Generate contextual answers using Gemini.
8. Provide relevant document page references.

## Project Structure

```text
AI-agent/
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── agent.py
├── tools.py
├── rag.py
├── database.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/saurabh17-7/AI-agent.git
cd AI-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Get your API key from Google AI Studio:

https://aistudio.google.com/apikey

Never commit your API key to GitHub.

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

## Example Prompts

### Web Search

- What are the latest trends in Generative AI?
- Find recent developments in cloud computing.

### Document Analysis

- Summarize my uploaded PDF.
- Extract the important points from this document.
- Explain the technical skills mentioned in my resume.

### Calculator

- Multiply 245 by 32.
- Calculate the sum of 450 and 780.

### Conversational Memory

- My name is Saurabh.
- What is my name?
- Continue our previous conversation.

## Cloud Deployment

The application is deployed using Streamlit Community Cloud.

Deployment workflow:

```text
Local Development
       ↓
GitHub Repository
       ↓
Streamlit Community Cloud
       ↓
Live Web Application
```

API credentials are configured securely using
Streamlit Cloud Secrets.

## Security and Limitations

- API credentials are excluded from version control.
- SQLite chat history is currently shared within an
  application instance.
- The application is designed primarily for single-user use.
- PDF embeddings are stored temporarily in memory.
- Uploaded documents are processed using Google's AI API.
- Scanned PDFs without extractable text require OCR.
- Cloud database storage may not survive application restarts.
- API usage is subject to Google Gemini quotas.

## Future Enhancements

- User authentication and authorization.
- Multiple independent chat sessions.
- User-specific conversational memory.
- Persistent vector database.
- PostgreSQL cloud database integration.
- Support for Word, Excel, and image files.
- Streaming AI responses.
- API rate limiting.
- Docker containerization.
- Automated CI/CD pipeline.

## Author

**Saurabh Pawar**

B.Tech — Electronics and Telecommunication Engineering

Interests: Generative AI, Cloud Computing, DevOps,
and Software Engineering.

GitHub: https://github.com/saurabh17-7

---

If you find this project useful, consider giving
the repository a star!

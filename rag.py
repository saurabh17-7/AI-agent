
from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from dotenv import load_dotenv

load_dotenv()


def process_pdf(uploaded_file):

    # Extract text from PDF
    reader = PdfReader(uploaded_file)

    documents = []

    for page_number, page in enumerate(reader.pages):

        text = page.extract_text()

        if text and text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={"page": page_number + 1}
                )
            )

    if not documents:
        raise ValueError("No readable text found in PDF.")

    # Split text into smaller chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    # Generate vector embeddings
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001"
    )

    # Store vectors
    vector_store = InMemoryVectorStore(embeddings)

    vector_store.add_documents(documents=chunks)

    return vector_store


def search_pdf(vector_store, question):

    results = vector_store.similarity_search(
        question,
        k=4
    )

    context = "\n\n".join(
        f"Page {doc.metadata['page']}:\n{doc.page_content}"
        for doc in results
    )

    return context

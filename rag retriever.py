from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="./pdf_db",
    embedding_function=embedding
)

retriever = db.as_retriever()

def query_pdf(question):

    docs = retriever.get_relevant_documents(
        question
    )

    return docs
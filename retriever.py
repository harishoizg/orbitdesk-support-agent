from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Folder containing the knowledge base
KNOWLEDGE_BASE = "knowledge_base"


def create_vectorstore():
    # Load all markdown files
    loader = DirectoryLoader(
    KNOWLEDGE_BASE,
    glob="*.md",
    loader_cls=TextLoader,
    loader_kwargs={"encoding": "utf-8"}
	)

    documents = loader.load()

    # Split documents into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    # Create embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Build FAISS vector store
    vectorstore = FAISS.from_documents(chunks, embeddings)

    return vectorstore


def retrieve(query):
    vectorstore = create_vectorstore()

    docs = vectorstore.similarity_search(query, k=3)

    return docs
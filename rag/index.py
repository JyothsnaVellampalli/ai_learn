from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv

load_dotenv()

file_path = Path(__file__).parent / "node-dev.pdf"

# loaded pdf file in to pages
loader = PyPDFLoader(file_path=file_path)
docs = loader.load()

# Split the doc into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=400
)
chunks = text_splitter.split_documents(documents=docs)

# vector embedding
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large",
)

# store vector embeddings
vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="test_collection"
)

# Indexing is done!

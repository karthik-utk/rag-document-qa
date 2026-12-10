import chromadb

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer

pdf_path = "documents/Syllabus.pdf"
loader = PyPDFLoader(pdf_path)
pages = loader.load()


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 800,
    chunk_overlap = 100
)

chunks = text_splitter.split_documents(pages)

client = chromadb.Client()

collection = client.create_collection(
    name="syllabus_collection"
)

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

texts = [chunk.page_content for chunk in chunks]
embeddings = embedding_model.encode(texts)

collection.add(
    ids=[str(i) for i in range(len(chunks))],
    documents=[chunk.page_content for chunk in chunks],
    embeddings=embeddings.tolist(),
    metadatas=[chunk.metadata for chunk in chunks]
)

def retrieve_chunks(question):

    question_embedding = embedding_model.encode([question])

    results = collection.query(
        query_embeddings=question_embedding.tolist(),
        n_results=3
    )

    for i in range(len(results["documents"][0])):
        print(f"\nResult {i+1}:")

        print("Page:", results["metadatas"][0][i]["page"] + 1)

        print("Content:")
        print(results["documents"][0][i])

retrieve_chunks("Who is the CEO of Google?")
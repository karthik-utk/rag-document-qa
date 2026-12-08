from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

pdf_path = "documents/Syllabus.pdf"
loader = PyPDFLoader(pdf_path)
pages = loader.load()


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 800,
    chunk_overlap = 100
)

chunks = text_splitter.split_documents(pages)

print('Total no of pages:',len(pages))
print('\nFirst 300 characters of first page:\n')
print(pages[0].page_content[:300])

print('Total chunks: ',len(chunks))
print('First chunk:\n',chunks[0])
print('\nSecond chunk:\n',chunks[1])
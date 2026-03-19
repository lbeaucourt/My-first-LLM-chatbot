# importing required modules
from pypdf import PdfReader
from pdf2image import convert_from_path
from langchain_classic.docstore.document import Document
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import CharacterTextSplitter
from langchain_ollama import OllamaEmbeddings

def read_pdf(file_path):
    # creating a pdf reader object
    reader = PdfReader(file_path)

    full_text = ""
    for page in reader.pages:
        full_text += page.extract_text()

    return full_text

def convert_pdf_to_image(file_path, dpi=100, max_size=(768, 768), jpeg_quality=65):
    images = convert_from_path(file_path, dpi=dpi)  # lower DPI = smaller image
    paths = []
    for i, image in enumerate(images):
        image.thumbnail(max_size)  # resize while preserving aspect ratio
        path = f'tmp/page{i}.jpg'
        image.save(path, 'JPEG', quality=jpeg_quality, optimize=True)
        paths.append(path)
    return paths
    
def get_vectorstore_retriever(raw_text: str):
    # 1. Wrap the raw text in a Document object
    docs = [Document(page_content=raw_text)]
  
    # 2. Split into smaller chunks
    splitter = CharacterTextSplitter(chunk_size=100, chunk_overlap=50)
    split_docs = splitter.split_documents(docs)
    
    # 3. Create embeddings and FAISS index
    embeddings = OllamaEmbeddings(model="paraphrase-multilingual")

    db = FAISS.from_documents(split_docs, embeddings)
  
    # 4. Return a retriever object
    return db.as_retriever(search_kwargs={"k": 1})
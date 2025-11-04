"""
Process and embed documents into ChromaDB
"""
from dotenv import load_dotenv
import os
import json
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from uuid import uuid4
import shutil

load_dotenv()

# Use local embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2",
    model_kwargs={'device': 'cpu'}
)

# Initialize ChromaDB
if os.path.exists(os.getenv("DATABASE_LOCATION")):
    shutil.rmtree(os.getenv("DATABASE_LOCATION"))

vector_store = Chroma(
    collection_name=os.getenv("COLLECTION_NAME"),
    embedding_function=embeddings,
    persist_directory=os.getenv("DATABASE_LOCATION"), 
)

# Text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    length_function=len,
    is_separator_regex=False,
)

def process_json_lines(file_path):
    extracted = []
    with open(file_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            extracted.append(obj)
    return extracted

# Process documents
file_content = process_json_lines(os.path.join(os.getenv("DATASET_STORAGE_FOLDER"), "data.txt"))

print(f"Processing {len(file_content)} articles...")

for i, line in enumerate(file_content):
    print(f"Processing: {line['title']}")
    
    texts = text_splitter.create_documents(
        [line['raw_text']], 
        metadatas=[{"source": line['url'], "title": line['title']}]
    )
    
    uuids = [str(uuid4()) for _ in range(len(texts))]
    vector_store.add_documents(documents=texts, ids=uuids)
    
    print(f"Added {len(texts)} chunks")

print("Embedding completed!")
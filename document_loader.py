from pathlib import Path

from langchain_community.document_loaders import ( TextLoader , PyPDFLoader , Docx2txtLoader )
from langchain_text_splitters import RecursiveCharacterTextSplitter

BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"


def load_documents(folder_path = None ):

    documents = []

    loaded_files = 0

    folder = Path(folder_path) if folder_path else KNOWLEDGE_BASE_DIR

    folder.mkdir(parents=True, exist_ok=True)

    for file_path in folder.iterdir():

        if not file_path.is_file():
            continue

        filename = file_path.name

        try:

            if filename.lower().endswith(".txt"):

                loader = TextLoader( str(file_path), encoding="utf-8")

                documents.extend(loader.load())

            elif filename.lower().endswith(".pdf"):

                loader = PyPDFLoader(str(file_path))

                documents.extend(loader.load())

            elif filename.lower().endswith(".docx"):

                loader = Docx2txtLoader(str(file_path))

                documents.extend(loader.load())

            else:
                continue

            loaded_files += 1
            print(f"Loaded: {filename}")

        except Exception as e :

            print(f"Error loading {filename} : {e}")

    if not documents:
        
        raise ValueError("No supported documents found in knowledge base.")
    
    splitter = RecursiveCharacterTextSplitter( chunk_size = 700, chunk_overlap = 100 )
    
    chunks = splitter.split_documents(documents)
    
    if not chunks:
        
        raise ValueError("No document chunks were generated.")
    
    print(f"Total files loaded: {loaded_files}")
    print(f"Total chunks generated: {len(chunks)}")
    
    return chunks

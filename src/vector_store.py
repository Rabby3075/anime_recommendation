from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings
from config.config import GROQ_API_KEY, MODEL_NAME
class VectorStoreBuilder:

    def __init__(self, csv_path: str, persist_dir: str="chroma_db"):
        self.csv_path = csv_path
        self.persist_dir = persist_dir
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        
    def build_and_save_vector_store(self):
        # Load documents from CSV
        loader = CSVLoader(file_path=self.csv_path, encoding='utf-8')
        documents = loader.load()
        # Split documents into chunks
        text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
        text = text_splitter.split_documents(documents)
        # Create and persist the vector store
        vector_store = Chroma.from_documents(text, self.embeddings, persist_directory=self.persist_dir)
        vector_store.persist() #save the vector store to disk
        
    def load_vector_store(self):
        # Load the persisted vector store
        return Chroma(persist_directory=self.persist_dir, embedding_function=self.embeddings)



    
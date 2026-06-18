import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_community.embeddings import HuggingFaceEmbeddings

class RAGPipeline:
    def __init__(self):
        self.embedding = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        self.db = None

    def load_documents(self):
        docs = []
        folder = "data"

        for file in os.listdir(folder):
            path = os.path.join(folder, file)

            if file.endswith(".pdf"):
                loader = PyPDFLoader(path)
                docs.extend(loader.load())

            elif file.endswith(".txt") or file.endswith(".md"):
                loader = TextLoader(path)
                docs.extend(loader.load())

        return docs

    def build_vectorstore(self):
        docs = self.load_documents()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )

        chunks = splitter.split_documents(docs)

        self.db = FAISS.from_documents(chunks, self.embedding)
        self.db.save_local("vectorstore")

    def retrieve(self, query):
        if not self.db:
            self.db = FAISS.load_local(
                "vectorstore",
                self.embedding,
    allow_dangerous_deserialization=True
        )

        return self.db.similarity_search_with_score(query, k=3)
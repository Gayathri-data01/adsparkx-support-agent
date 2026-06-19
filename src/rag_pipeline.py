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

        # 👉 Auto initialize vector DB on startup
        self._ensure_vectorstore()

    # ---------------- LOAD DOCUMENTS ----------------
    def load_documents(self):
        docs = []
        folder = "data"

        if not os.path.exists(folder):
            return docs

        for file in os.listdir(folder):
            path = os.path.join(folder, file)

            try:
                if file.endswith(".pdf"):
                    loader = PyPDFLoader(path)
                    docs.extend(loader.load())

                elif file.endswith(".txt") or file.endswith(".md"):
                    loader = TextLoader(path, encoding="utf-8")
                    docs.extend(loader.load())

            except Exception as e:
                print(f"Error loading {file}: {e}")

        return docs

    # ---------------- BUILD VECTOR DB ----------------
    def build_vectorstore(self):
        docs = self.load_documents()

        if not docs:
            print("No documents found in data/")
            return

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )

        chunks = splitter.split_documents(docs)

        self.db = FAISS.from_documents(chunks, self.embedding)
        self.db.save_local("vectorstore")

    # ---------------- AUTO INITIALIZE ----------------
    def _ensure_vectorstore(self):
        """
        Ensures vector DB exists in deployment (Streamlit Cloud fix)
        """
        if not os.path.exists("vectorstore"):
            print("Vectorstore not found. Building new one...")
            self.build_vectorstore()

        try:
            self.db = FAISS.load_local(
                "vectorstore",
                self.embedding,
                allow_dangerous_deserialization=True
            )
        except Exception as e:
            print("Error loading vectorstore. Rebuilding...", e)
            self.build_vectorstore()
            self.db = FAISS.load_local(
                "vectorstore",
                self.embedding,
                allow_dangerous_deserialization=True
            )

    # ---------------- RETRIEVAL ----------------
    def retrieve(self, query):
        if self.db is None:
            self._ensure_vectorstore()

        return self.db.similarity_search_with_score(query, k=3)
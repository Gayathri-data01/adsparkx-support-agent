from src.rag_pipeline import RAGPipeline

rag = RAGPipeline()
rag.build_vectorstore()

print("Vector database created successfully!")
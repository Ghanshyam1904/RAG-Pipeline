from src.data_loader import load_all_documents
from src.embedding import EmbeddingPipeline
from src.vectorstore import FaissVectorStore
# from src.vectorstore import FaissVectorStore
# from src.search import RAGSearch

# Exmple usage

if __name__ == "__main__":
    docs = load_all_documents("data")
    # chunks = EmbeddingPipeline().embed_chunks(docs)
    # chunk_vectors = EmbeddingPipeline().embed_chunks(chunks)
    # print(chunk_vectors)   
    #print(docs)
    
    store=FaissVectorStore('faiss_store')
    # store.build_from_documents(docs)
    store.load()
    pr = input("Enter your query: ")
    print(store.query(pr, top_k=3))
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from app.config.config import DB_FAISS_PATH
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)


def load_vector_store():
    """
    Loads the FAISS vector store from disk.
    """
    try:
        logger.info("Loading FAISS vector store")

        embedding_model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        vectorstore = FAISS.load_local(
            DB_FAISS_PATH,
            embedding_model,
            allow_dangerous_deserialization=True
        )

        logger.info("FAISS vector store loaded successfully")
        return vectorstore

    except Exception as e:
        error_message = CustomException("Failed to load FAISS vector store", e)
        logger.error(str(error_message))
        raise error_message


def retrieve_chunks(query: str, top_k: int = 4):
    """
    Retrieves top-k relevant chunks for a given query.
    """
    try:
        logger.info(f"Retrieving top {top_k} chunks for query")

        vectorstore = load_vector_store()
        results = vectorstore.similarity_search(query, k=top_k)

        retrieved_chunks = []
        for doc in results:
            retrieved_chunks.append({
                "content": doc.page_content,
                "page": doc.metadata.get("page"),
                "chunk_id": doc.metadata.get("chunk_id")
            })

        logger.info(f"Retrieved {len(retrieved_chunks)} chunks")
        return retrieved_chunks

    except Exception as e:
        error_message = CustomException("Failed during retrieval", e)
        logger.error(str(error_message))
        raise error_message


if __name__ == "__main__":
    # Simple test
    query = "What are the key risks to Qatar’s economy?"

    chunks = retrieve_chunks(query)

    for i, chunk in enumerate(chunks, start=1):
        print(f"\n--- Chunk {i} (Page {chunk['page']}) ---")
        print(chunk["content"][:500], "...")

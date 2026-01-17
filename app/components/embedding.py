import json
import os

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from app.config.config import DATA_PATH, DB_FAISS_PATH
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)


def get_embedding_model():
    try:
        logger.info("Initializing HuggingFace embedding model")

        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        logger.info("Embedding model loaded successfully")
        return embeddings

    except Exception as e:
        error_message = CustomException("Failed to initialize embedding model", e)
        logger.error(str(error_message))
        raise error_message


def create_faiss_index():
    try:
        chunks_path = os.path.join(DATA_PATH, "chunks.json")

        logger.info("Loading chunks from chunks.json")
        with open(chunks_path, "r", encoding="utf-8") as f:
            chunks = json.load(f)

        texts = [chunk["content"] for chunk in chunks]
        metadatas = [
            {
                "chunk_id": chunk["chunk_id"],
                "page": chunk["page"]
            }
            for chunk in chunks
        ]

        logger.info(f"Total chunks to embed: {len(texts)}")

        embedding_model = get_embedding_model()

        logger.info("Creating FAISS vector store")
        vectorstore = FAISS.from_texts(
            texts=texts,
            embedding=embedding_model,
            metadatas=metadatas
        )

        os.makedirs(DB_FAISS_PATH, exist_ok=True)
        vectorstore.save_local(DB_FAISS_PATH)

        logger.info(f"FAISS index saved at {DB_FAISS_PATH}")
        print("✅ FAISS index created successfully")

    except Exception as e:
        error_message = CustomException("Failed to create FAISS index", e)
        logger.error(str(error_message))
        raise error_message


if __name__ == "__main__":
    create_faiss_index()

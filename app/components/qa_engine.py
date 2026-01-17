from groq import Groq
from dotenv import load_dotenv
load_dotenv()
from app.components.retriever import retrieve_chunks
from app.config.config import GROQ_API_KEY
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)


def generate_answer(query: str, top_k: int = 4):
    """
    Generates a grounded answer using retrieved chunks and Groq LLM.
    """
    try:
        logger.info("Retrieving relevant chunks for RAG")

        chunks = retrieve_chunks(query, top_k=top_k)

        context = ""
        pages = set()

        for chunk in chunks:
            context += f"\n(Page {chunk['page']}): {chunk['content']}\n"
            pages.add(chunk["page"])

        prompt = f"""
You are an AI assistant answering questions strictly from the provided context.

Rules:
- Use ONLY the context below.
- If the answer is not found, say "The information is not available in the document."
- Be concise and factual.

Context:
{context}

Question:
{query}

Answer:
"""

        logger.info("Calling Groq LLM")

        client = Groq(api_key=GROQ_API_KEY)

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )

        answer = response.choices[0].message.content.strip()

        return {
            "answer": answer,
            "sources": sorted(list(pages)),
            "evidence": chunks
        }

    except Exception as e:
        error_message = CustomException("Failed to generate RAG answer", e)
        logger.error(str(error_message))
        raise error_message


if __name__ == "__main__":
    question = "What are the key risks to Qatar’s economy?"

    result = generate_answer(question)

    print("\nAnswer:\n", result["answer"])
    print("\nSource Pages:", result["sources"])

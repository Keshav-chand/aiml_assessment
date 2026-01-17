import json
import os

from app.config.config import DATA_PATH, CHUNK_SIZE
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)


def chunk_text(parsed_pages):
    try:
        chunks = []
        chunk_id = 1

        for page_data in parsed_pages:
            page_number = page_data["page"]
            text = page_data["content"]

            paragraphs = text.split("\n")
            current_chunk = ""

            for para in paragraphs:
                para = para.strip()
                if not para:
                    continue

                if len(current_chunk) + len(para) > CHUNK_SIZE:
                    chunks.append({
                        "chunk_id": chunk_id,
                        "page": page_number,
                        "content": current_chunk.strip()
                    })
                    chunk_id += 1
                    current_chunk = para
                else:
                    current_chunk += " " + para

            if current_chunk.strip():
                chunks.append({
                    "chunk_id": chunk_id,
                    "page": page_number,
                    "content": current_chunk.strip()
                })
                chunk_id += 1

        return chunks

    except Exception as e:
        error_message = CustomException("Failed during chunking", e)
        logger.error(str(error_message))
        raise error_message


if __name__ == "__main__":
    try:
        input_path = os.path.join(DATA_PATH, "parsed_pages.json")
        output_path = os.path.join(DATA_PATH, "chunks.json")

        logger.info("Loading parsed pages")
        with open(input_path, "r", encoding="utf-8") as f:
            parsed_pages = json.load(f)

        logger.info("Creating chunks")
        chunks = chunk_text(parsed_pages)

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(chunks, f, indent=2, ensure_ascii=False)

        logger.info(f"Created {len(chunks)} chunks")
        print(f"✅ Created {len(chunks)} chunks")
        print(f"📦 Output saved to {output_path}")

    except Exception as e:
        error_message = CustomException("Chunker execution failed", e)
        logger.error(str(error_message))
        raise error_message

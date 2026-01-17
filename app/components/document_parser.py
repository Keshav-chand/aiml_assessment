import json
import os
from pypdf import PdfReader


def is_table(text: str) -> bool:
    numeric_ratio = sum(c.isdigit() for c in text) / max(len(text), 1)
    return (
        "Table" in text[:100]
        or numeric_ratio > 0.15
    )


def parse_pdf(pdf_path: str):
    reader = PdfReader(pdf_path)
    parsed_pages = []

    for page_index, page in enumerate(reader.pages):
        text = page.extract_text()

        if not text:
            continue

        cleaned_text = "\n".join(
            line.strip()
            for line in text.splitlines()
            if line.strip()
        )

        content_type = "table" if is_table(cleaned_text) else "text"

        parsed_pages.append({
            "type": content_type,
            "page": page_index + 1,
            "content": cleaned_text
        })

    return parsed_pages


if __name__ == "__main__":
    PDF_PATH = "data/qatar_test_doc.pdf"
    OUTPUT_PATH = "data/parsed_pages.json"

    os.makedirs("data", exist_ok=True)

    parsed_data = parse_pdf(PDF_PATH)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(parsed_data, f, indent=2, ensure_ascii=False)

    print(f"✅ Parsed {len(parsed_data)} pages")
    print(f"📄 Output saved to {OUTPUT_PATH}")

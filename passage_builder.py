import re

def build_passages(text: str, document_id: str, max_chars: int = 900):
    chunks = [x.strip() for x in re.split(r"\n\s*\n", text) if x.strip()]
    return [
        {"passage_id": f"{document_id}-P{i:03d}", "document_id": document_id, "text": chunk}
        for i, chunk in enumerate(chunks, 1) if len(chunk) <= max_chars
    ]

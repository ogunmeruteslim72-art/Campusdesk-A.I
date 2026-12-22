from pathlib import Path
from App.ingestion.extractor import extract_pdf
from App.ingestion.passage_builder import build_passages

def ingest_pdf(path: str | Path, document_id: str):
    return build_passages(extract_pdf(path), document_id)

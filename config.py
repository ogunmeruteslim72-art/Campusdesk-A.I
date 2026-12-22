from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "Data"
DOCS_DIR = DATA_DIR / "Notices"
MODEL_DIR = ROOT / "Model" / "checkpoints"
TOP_K = 3
INTENTS = ["deadline", "eligibility", "documents", "fees"]

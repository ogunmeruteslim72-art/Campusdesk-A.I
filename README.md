vb# Campusdesk-A.I
CampusDesk AI is a bilingual (English and Nigerian Pidgin) campus bursary assistance platform developed as a helpdesk prototype for the Federal University of Aderin. The system provides accurate responses to students' bursary-related enquiries using verified and approved bursary notice documents. It incorporates intent classification, evidence-based information retrieval, and context-grounded response generation with appropriate citations. It also includes a safe abstention mechanism to prevent the provision of unsupported information, alongside a simulated voice interaction feature to enhance accessibility and user experience.
# 1. Project Overview and problem Statement 
Students often find it difficult to access accurate bursary information due to scattered notices and changing requirements. CampusDesk AI addresses this challenge by providing a bilingual (English and Nigerian Pidgin) question-answering system that retrieves information from approved bursary documents, provides cited responses, and abstains when reliable evidence is unavailable.
# 2. Project Objectives and Intended Users 
Objective   
- To provide bilingual bursary support in English and Nigerian Pidgin.  
- To classify users' enquiries into relevant categories, including deadlines, eligibility, required documents, and fees.
- To retrieve relevant information from approved bursary documents.
- To ensure that updated bursary amendments take priority over outdated information.
- To generate evidence-based answers with citations and safely decline unsupported questions.
- To support voice interaction through speech transcription and synthesis.
- To evaluate the system using automated tests and bilingual evaluation.
Intended users
- Prospective and current students seeking bursary information.
- Student support and helpdesk staff using AI-assisted bursary services.
- Course and project evaluators assessing the system's implementation, accuracy, and reliability.
# 3. Features and Capabilities
- PDF/CSV Document Ingestion: Supports uploading and processing PDF and CSV documents with source information.
- Bilingual Intent Classification: Uses 120 English and Nigerian Pidgin samples to identify users' enquiries.
- Machine Learning Classification: Implements TF-IDF and Logistic Regression with a trained model checkpoint.
- Transformer Fine-Tuning: Provides a DistilBERT training workflow for Google Colab and GPU execution.
- Evidence-Based Retrieval: Retrieves relevant information from approved bursary documents and prioritises recent amendments.
- Bilingual R. nesponse Generation: Provides answers in English and Nigerian Pidgin with supporting citations.
- Safe Abstention: Avoids providing answers when sufficient supporting information is unavailable.
- Simulated Voice Interaction: Supports speech-to-text and text-to-speech workflows for offline testing.
- System Integration: Combines classification, retrieval, response generation, and voice functionality through the CampusDeskUI orchestrator.
- Automated Testing: Includes 55 automated tests to evaluate system functionality.
- End-to-End Evaluation: Includes an evaluation report covering 24 prompts and 4 voice test records.
# 4. System Architecture
CampusDesk AI operates through a modular processing pipeline consisting of the following stages:
- Student Input: Accepts questions through text or voice input.
- Speech-to-Text: Converts voice input into text for processing.
- Language and Intent Classification: Identifies the user's language and the purpose of the enquiry.
- Notice Retrieval: Searches approved bursary documents for relevant information.
- Evidence Ranking: Ranks retrieved passages and selects the three most relevant results, considering user intent and recent amendments.
- Response Generation: Produces answers based on the selected evidence.
- Citation and Evidence Validation: Verifies supporting information, attaches citations, and prevents unsupported responses.
- Response Delivery: Returns the answer in English or Nigerian Pidgin, with optional text-to-speech output.
Supporting Components
The system also includes:
- Bursary notice documents and source records.
- Passage index and metadata.
- TF-IDF baseline intent classifier.
- Hugging Face transformer classification workflow.
- Automated testing and evaluation framework.
# 5. Architecture Diagramm (Mermaid) 
flowchart TD
    A[Student] --> B[Text or Voice Input]
    B -->|Voice path| C[Speech-to-Text]
    B -->|Text path| D[Language and Intent Classification]
    C --> D
    D --> E[Notice Retrieval]
    E --> F[Evidence Ranking and Top-3 Selection]
    F --> G[Grounded Response Generation]
    G --> H[Citation and Evidence Validation]
    H --> I[English or Nigerian Pidgin Response]
    I --> J[Student]

    K[Notice Corpus and Source Manifest] --> E
    L[Passage Index and Metadata] --> E
    M[TF-IDF Baseline Classifier] --> D
    N[Hugging Face Classifier Workflow] --> D
    O[Evaluation and Testing Layer] -. validates .-> D
    O -. validates .-> E
    O -. validates .-> G
    O -. validates .-> H
# 6. Major Architecture Components
- app/ingestion : Extracts text from PDFs/CSV (extractor.py), normalizes content (parser.py), builds passage records (passage_builder.py), and runs the ingestion pipeline (pipeline.py).
- data/manifests/bursary_source_manifest.json: Source-of-truth provenance manifest (document IDs, versions, authority, dates, amendment relationships, reuse permissions).
- data/processed/: Normalized documents, chunked passages, and the labelled intent dataset/split report used by retrieval and classification.
- app/classification/baseline.py: TF-IDF + Logistic Regression baseline intent classifier with train/select/evaluate/load/predict utilities.
- app/classification/hf_classifier.py: Hugging Face transformer workflow wrapper/config (DistilBERT) for Colab/GPU fine-tuning; includes a generated runnable training script.
- app/retrieval/engine.py: Intent-aware lexical retrieval over passages, amendment-aware filtering/ranking, top-k selection, and evidence trace.
- app/generation/generator.py: Bilingual response generator (EN/PCM) that grounds answers in retrieved passages, adds citations, and abstains when evidence is insufficient.
- app/voice/audio.py: Simulated STT/TTS wrappers for offline testing (transcript/audio metadata interfaces).
- app/ui/interface.py: CampusDeskUI orchestrator that runs the full query flow end-to-end.
- app/evaluation/e2e_eval.py: End-to-end evaluation runner for 24 bilingual prompts and voice test records.
- tests/: Pytest suite covering ingestion, dataset integrity, baseline classifier, retrieval, generation, voice, and UI orchestration.
# 7. Technology Stack and Model Identifiers
Language / runtime
- Python 3 (tested in a Python 3.12 environment)
Core libraries (runtime/tests)
- pypdf (PDF extraction)
- scikit-learn (TF-IDF + Logistic Regression baseline)
- joblib, numpy (model persistence/numerics)
- pytest (tests)
- pydantic, python-dotenv (project dependencies listed in requirements.txt)
Model identifiers
- Baseline (trained, included): TF-IDF (word + char_wb) + Logistic Regression (scikit-learn), artifacts in models/classifiers/tfidf_logistic_regression/.
- Transformer workflow (prepared, not executed locally): distilbert-base-uncased (Hugging Face Transformers workflow in app/classification/hf_classifier.py / scripts/train_hf_transformer.py).
Optional (for HF training only, not required for baseline/tests)
- torch, transformers, datasets, accelerate (Colab/GPU environment)
# 8. Repository Structure
.
├── README.md
├── FINAL_ACCEPTANCE_REPORT.md
├── IMPLEMENTATION_STATUS.md
├── SUBMISSION_MANIFEST.md
├── submission_manifest.json
├── requirements.txt
├── .gitignore
├── app/
│   ├── classification/      # TF-IDF baseline + HF classifier workflow
│   ├── evaluation/          # End-to-end evaluation runner
│   ├── generation/          # Grounded bilingual response generator
│   ├── ingestion/           # PDF/CSV extraction, parsing, passage builder, pipeline
│   ├── retrieval/           # Intent-aware ranking, amendment handling, evidence trace
│   ├── ui/                  # End-to-end helpdesk orchestrator
│   └── voice/               # Simulated STT/TTS wrappers
├── data/
│   ├── raw/                 # Source bursary PDFs/CSV (BUR-001..BUR-008)
│   ├── manifests/           # Source provenance manifest
│   ├── processed/           # Normalized docs, passages, intent dataset & report
│   └── evaluation/          # Baseline metrics/predictions and E2E report
├── models/
│   └── classifiers/
│       └── tfidf_logistic_regression/   # Trained baseline checkpoint + config/metadata
├── scripts/
│   └── train_hf_transformer.py          # HF training workflow script (Colab/GPU)
└── tests/                   # Pytest suite
# 9. Installation and Environment Setup
Prerequisites
- Python 3.10+ (3.12 recommended)
- pip and venv

- Python 3.10+ (3.12 recommended)
- pip and venv
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 15. Retrieval and Top-Three Evidence Selection
- Retrieval implementation: app/retrieval/engine.py
- Input: user query (+ optional detected intent)
- Corpus: data/processed/passages.json (chunked passages with document/section metadata)
- Method: lexical overlap scoring with intent-aware boosts and document/section heuristics
- Output: top-k passages (default k=3), evidence trace, applied amendment IDs, and sufficient_evidence flag
  The retriever returns passage metadata (document ID/title, section, page range, source filename, amendment relationship) to support citation and auditability.
# 16. Amendment Handling and Cross-Document Retrieval
- Source amendment relationship is declared in data/manifests/bursary_source_manifest.json:
   BUR-005 is a partial_amendment_of BUR-001 (effective 2025-02-01).
- Retrieval applies amendment-aware filtering/ranking so amended eligibility/CGPA guidance is prioritized over superseded BUR-001 guidance for overlapping sections.
- Retrieval still preserves non-conflicting information and can surface evidence across multiple documents (cross-document retrieval) when relevant.
# 17. Grounded Answer Generation, Citations and Abstention
- Generation implementation: app/generation/generator.py
- The generator uses retrieved passages (not free-form hallucinated facts) to compose a response.
- Responses include citations to source documents/sections (evidence-backed output).
- If retrieval evidence is insufficient, the system abstains with a safe fallback message asking the user to consult official channels.
This behavior is covered by automated tests (including abstention and amendment-aware generation cases).
# 18. English and Nigerian Pidgin Support
- Query language is detected with lightweight heuristics (EN/PCM).
- Generation supports both English (en) and Nigerian Pidgin (pcm) responses.
- The intent dataset includes parallel EN/PCM examples for the same family scenarios.
- End-to-end evaluation includes bilingual scenario pairs (English + Pidgin).
# 19. Voice Input, Transcription and Editable Transcript Workflow
- Voice implementation: app/voice/audio.py (simulated wrappers for offline/local testing)
- STT (speech-to-text): transcribe_audio(...) accepts a transcript or audio path and returns transcript/confidence metadata (simulated).
- Editable transcript workflow: the UI/orchestrator accepts text queries (process_query(query=...)), so a transcribed transcript can be reviewed/edited by the user before submission.
- TTS (text-to-speech): synthesize_speech(...) returns audio metadata (format/duration/status) for a generated response.
No production ASR/TTS model is bundled; voice components are interface-level/simulated for reproducible offline testing.
# 20. Evaluation Methodology and Actual Results
Automated tests
- Command: PYTHONPATH=. python -m pytest
- Result (verified): 55 passed
End-to-end bilingual evaluation
- Script: app/evaluation/e2e_eval.py
- Report: data/evaluation/e2e_evaluation_report.json
- Scenario set: 12 bilingual scenario pairs (24 prompts) + 4 voice test records
Actual E2E metrics (from report):
- Retrieval recall@3: 79.17% (19/24)
- Supported answers: 83.33% (20/24)
- Bilingual consistency: verified across EN and PCM prompts
- Unknown handling: abstention path tested/verified
  The E2E report also records fragile/failure cases (e.g., some retrieval misses on specific prompts) for transparency.
# 21. Test Execution Instructions
Run all tests from the repository root:
PYTHONPATH=. python -m pytest
Run specific test modules (examples):
PYTHONPATH=. python -m pytest tests/test_retrieval.py
PYTHONPATH=. python -m pytest tests/test_generation.py
# 22. Privacy and Data-Handling Considerations
- The repository uses a project bursary corpus and a synthetic labelled intent dataset; no real student personal records are included.
- Queries are processed locally by the code in this repository; no external API calls are required for the baseline/tests.
- Voice STT/TTS in this repo are simulated wrappers; no audio is sent to third-party services by default.
- Do not commit secrets (.env is ignored) or real personal data into the corpus or logs.
- Source reuse permissions are tracked in
  data/manifests/bursary_source_manifest.json.
# 23. Known Limitations and Outstanding Work
- No baseline training notebook (.ipynb) is included (none exists in the current repo/original archive). Training is documented via scripts/artifacts.
- Hugging Face transformer training workflow is prepared but not executed locally; no HF checkpoint is included.
- TF-IDF baseline is the only trained classifier checkpoint included.
- Voice STT/TTS are simulated/offline wrappers, not production ASR/TTS integrations.
- E2E retrieval recall@3 is 79.17% (19/24), so some prompts still miss top-3 evidence.
- The technical report is intentionally excluded from the submission package pending user-authored writing.
- No deployed web UI/API is included; interaction is via Python orchestrator/scripts.
# 24. Reproducibility Instructions
From a clean environment:
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run tests
PYTHONPATH=. python -m pytest

# Run end-to-end evaluation (regenerates data/evaluation/e2e_evaluation_report.json)
PYTHONPATH=. python app/evaluation/e2e_eval.py

# (Optional) Re-run ingestion pipeline
PYTHONPATH=. python -m app.ingestion.pipeline
Expected verified outcomes (this workspace):
- Pytest: 55 passed
- E2E: search total_prompts=24, retrieval_recall_at_3_percentage=79.17, supported_answers_percentage=83.33
# 25. Example Questions and Demonstration Workflow
Example questions (English)
- "What are the eligibility requirements for applying for a bursary?"
- "When does the bursary application portal close?"
- "What supporting documents are required for a successful bursary application?"
- "How can applicants check the status of their bursary applications?"
Example questions (Nigerian Pidgin)
- "Wetin person need to qualify for bursary?"
- "When bursary application go close?"
- "Which documents person need to submit for bursary application?"
- "How person go take check the status of e bursary application?"
PYTHONPATH=. python - <<'PY'
from app.ui.interface import CampusDeskUI

ui = CampusDeskUI()
queries = [
    "What are eligibility requirements for applying for a bursary?",
    "Wetin person need to qualify for bursary?",
    "What supporting documens are required for a successful bursary application?",
]
for q in queries:
    r = ui.process_query(q)
    g = r["generation"]
    print("---")
    print(q)
    print("Intent:", r["intent"])
    print("Lang:", g["language"])
    print("Answer:", g["response"])
    print("Citations:", g["citations"])
PY
For a voice-style demo (simulated), pass a transcript to transcribe_audio(...) or call process_query(..., include_audio=True) to receive TTS metadata alongside the grounded answer.

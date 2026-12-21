# CampusDesk AI

Campusdesk AI is a bilingual (English and Nigerian Pidgin) campus bursary assistance platform developed as a helpdesk prototype for the fictional Federal University of Aderin. The system provides responses to students' bursary-related enquiries using project bursary notice documents. It combines intent classification, evidence-based information retrieval, and context-grounded response generation with citations and safe abstention. It also includes a simulated voice workflow for accessibility testing.

> **Project status:** This README documents the intended design and the implementation status reported for the repository. Features marked as prepared, simulated, or outstanding must not be presented as fully implemented or production-ready.

## 1. Project Overview and Problem Statement

Students may find it difficult to access accurate bursary information when notices, eligibility rules, deadlines, fees, and document requirements are spread across multiple sources. Manual searching can be slow and may lead to outdated information being used, especially when a policy is amended.

CampusDesk AI addresses this challenge through a bilingual question-answering workflow. It classifies a student's enquiry, retrieves relevant evidence from the project bursary documents, provides a cited response, and abstains when the available evidence is insufficient.

## 2. Project Objectives and Intended Users

### Objectives

- Provide bursary support in English and Nigerian Pidgin.
- Classify users' enquiries into deadlines, eligibility, required documents, and fees.
- Retrieve relevant information from the project bursary documents.
- Give applicable amendments priority over superseded information.
- Generate evidence-based answers with citations.
- Abstain safely when the retrieved evidence does not support an answer.
- Provide a voice-oriented workflow through transcription and speech-synthesis interfaces.
- Evaluate the system using automated tests and bilingual end-to-end evaluation.

### Intended users

- Prospective and current students seeking bursary information.
- Student support and helpdesk staff exploring AI-assisted bursary support.
- Course and project evaluators reviewing the implementation, evidence, and reproducibility.

## 3. Features and Capabilities

- **PDF/CSV document ingestion:** Extracts and processes bursary notice content and source metadata.
- **Bilingual intent classification:** Uses labelled English and Nigerian Pidgin examples for four enquiry categories.
- **Machine-learning baseline:** Implements TF-IDF and Logistic Regression with a reported trained checkpoint.
- **Transformer training workflow:** Includes a DistilBERT training workflow intended for a compatible Colab/GPU environment. The workflow is documented as prepared, not as an already trained model.
- **Evidence-based retrieval:** Searches processed bursary passages and prioritises relevant evidence.
- **Amendment-aware retrieval:** Accounts for the documented relationship between an amendment and the notice it changes.
- **Bilingual response generation:** Produces English or Nigerian Pidgin responses based on retrieved evidence.
- **Safe abstention:** Avoids presenting unsupported information as fact.
- **Simulated voice workflow:** Provides offline-test interfaces for speech-to-text and text-to-speech; these are not production speech services.
- **System orchestration:** Connects classification, retrieval, generation, and voice interfaces through `CampusDeskUI`.
- **Automated tests:** The repository README reports 55 passing tests; rerun the test command to confirm the current checkout.
- **End-to-end evaluation:** The repository README reports an evaluation set of 24 prompts and four voice test records; inspect the evaluation artefacts before relying on the reported results.

## 4. System Architecture

CampusDesk AI follows a modular processing pipeline:

1. **Student input:** Accepts a typed question or a voice transcript.
2. **Speech-to-text path:** A voice transcript is supplied through the simulated transcription interface.
3. **Language and intent classification:** Identifies the language and enquiry category.
4. **Notice retrieval:** Searches the processed bursary documents.
5. **Evidence ranking:** Ranks passages and selects up to three relevant results, considering intent and amendment information.
6. **Response generation:** Produces an answer from the selected evidence.
7. **Citation and evidence validation:** Associates the response with supporting source information and checks whether evidence is sufficient.
8. **Response delivery:** Returns the answer in English or Nigerian Pidgin, with simulated speech output available through the voice interface.

## 5. Architecture Diagram (Mermaid)

```mermaid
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
```

## 6. Major Architecture Components

The following paths describe the structure documented for the project. Confirm that each path exists in the current GitHub repository before treating it as verified.

- `app/ingestion/`: Extracts PDF/CSV content, normalises text, builds passage records, and runs ingestion.
- `data/manifests/bursary_source_manifest.json`: Records source provenance, versions, dates, amendment relationships, and reuse permissions.
- `data/processed/`: Stores processed documents, passages, and labelled intent data/split information.
- `app/classification/baseline.py`: Provides the TF-IDF and Logistic Regression baseline workflow.
- `app/classification/hf_classifier.py`: Provides the Hugging Face transformer workflow/configuration.
- `app/retrieval/engine.py`: Performs passage retrieval, ranking, amendment-aware handling, and evidence tracing.
- `app/generation/generator.py`: Generates bilingual responses from retrieved passages, with citations and abstention.
- `app/voice/audio.py`: Provides simulated speech-to-text and text-to-speech interfaces.
- `app/ui/interface.py`: Provides the `CampusDeskUI` orchestration interface.
- `app/evaluation/e2e_eval.py`: Runs the end-to-end evaluation workflow.
- `tests/`: Contains automated tests for project components.

## 7. Technology Stack and Model Identifiers

### Language and runtime

- Python 3
- Python 3.12 was the environment reported in the original project documentation.

### Core libraries

- `pypdf` — PDF text extraction.
- `scikit-learn` — TF-IDF and Logistic Regression.
- `joblib` — model persistence.
- `numpy` — numerical operations.
- `pytest` — automated testing.
- `pydantic` and `python-dotenv` — project dependencies listed in the requirements file.

### Model identifiers

- **Baseline:** TF-IDF (word and character features) with Logistic Regression.
- **Transformer workflow:** `distilbert-base-uncased` through Hugging Face Transformers. The original README states that this workflow was prepared but not executed and that no fine-tuned checkpoint was produced.

Optional packages for transformer training may include `torch`, `transformers`, `datasets`, and `accelerate`.

## 8. Repository Structure

The repository screenshot shows the top-level folders `app`, `data`, `docs`, `models`, and `tests`, together with `.gitignore`, `README.md`, and `requirements.txt`.

The intended organisation is:

```text
.
├── README.md
├── requirements.txt
├── .gitignore
├── app/
│   ├── classification/
│   ├── evaluation/
│   ├── generation/
│   ├── ingestion/
│   ├── retrieval/
│   ├── ui/
│   └── voice/
├── data/
│   ├── raw/
│   ├── manifests/
│   ├── processed/
│   └── evaluation/
├── docs/
├── models/
│   └── classifiers/
├── tests/
└── scripts/
    └── train_hf_transformer.py
```

This is a guide to the documented structure, not a guarantee that every listed subfolder or file is currently present. Check the repository before adding or referring to individual files.

## 9. Installation and Environment Setup

### Prerequisites

- Python 3.10 or later (Python 3.12 is recommended in the original project documentation).
- `pip`.
- A terminal or command prompt.

### Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

The baseline, retrieval, generation, tests, and evaluation should use the dependencies listed in `requirements.txt`. Transformer training may require additional packages and a compatible compute environment.

## 10. Application Launch Instructions

The original project documentation describes a Python orchestrator interface, not a deployed production web application.

Run commands from the repository root. If the documented modules are present, a sample query can be run with:

```bash
PYTHONPATH=. python - <<'PY'
from app.ui.interface import CampusDeskUI

ui = CampusDeskUI()
result = ui.process_query(
    "When is the bursary application deadline?",
    include_audio=False
)
print(result["generation"]["response"])
print(result["generation"]["citations"])
PY
```

To run the ingestion pipeline, if available:

```bash
PYTHONPATH=. python -m app.ingestion.pipeline
```

To run end-to-end evaluation, if available:

```bash
PYTHONPATH=. python app/evaluation/e2e_eval.py
```

If a command fails, check the actual repository paths and module names rather than assuming the file is present.

## 11. Dataset and Source-Document Provenance

### Source documents described in the original README

| ID | Document title | Version/date | Format |
|---|---|---|---|
| BUR-001 | Bursary Eligibility Criteria and Requirements | v1.0, 2024-09-01 | PDF |
| BUR-002 | Bursary Application Deadline and Submission Guidelines | v1.0, 2024-09-30 | PDF |
| BUR-003 | Bursary Fees, Payment Instructions and Refund Policy | v1.0, 2024-09-01 | PDF |
| BUR-004 | Bursary Application Document Checklist | v1.1, 2024-10-15 | CSV |
| BUR-005 | Amended Bursary Eligibility Criteria | v2.0, 2025-02-01 | PDF |
| BUR-006 | Bilingual Bursary Application Guidelines (English and Nigerian Pidgin) | v1.0, 2024-11-01 | PDF |
| BUR-007 | Bursary Selection Committee Decision Timeline | v1.0, 2024-09-01 | PDF |
| BUR-008 | Bursary Recipient Handbook 2024/25 | v1.2, 2024-10-01 | PDF |

### Provenance

The original README identifies `data/manifests/bursary_source_manifest.json` as the source manifest. It describes the documents as synthetic project materials attributed to the fictional Federal University of Aderin Bursary Office and marked reusable with attribution.

These are project demonstration documents. They must not be represented as real or officially issued university bursary notices. Confirm the manifest and the eight source files in the repository before claiming that all eight are included.

## 12. Intent Classification Workflow

### Intent categories

The classifier is designed to identify four categories:

1. `deadlines`
2. `eligibility`
3. `required_documents`
4. `fees`

### Dataset description

The original README reports:

- 120 labelled examples in total.
- 60 English examples and 60 Nigerian Pidgin examples.
- 30 examples per intent, with 15 in each language per intent.
- A family-level split of 80 training, 20 validation, and 20 test examples.
- Split seed: `20260514`.
- A reported check for family overlap, duplicate text, missing fields, and language representation.

Verify the dataset and split report in the repository before relying on these figures.

### Inference flow

1. A user query is passed to the classifier or application orchestrator.
2. The baseline classifier predicts an intent and confidence value.
3. The predicted intent can be used to prioritise relevant passages during retrieval.

## 13. TF-IDF Baseline Configuration and Actual Metrics

### Baseline model

- Model: TF-IDF with Logistic Regression.
- Vectorisation: word and `char_wb` character features.
- Word n-grams: `(1, 2)`.
- Character n-grams: `(3, 5)`.
- Logistic Regression settings reported in the original README: `C=1.0`, `max_iter=1000`, `random_seed=42`.
- Model selection: validation macro-F1, then accuracy.

### Results reported in the original README

| Split | Samples | Accuracy | Macro-F1 |
|---|---:|---:|---:|
| Validation | 20 | 1.0000 | 1.0000 |
| Test | 20 | 0.7500 | 0.7189 |

Reported per-intent test results:

| Intent | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| deadlines | 1.0000 | 0.5000 | 0.6667 | 4 |
| eligibility | 0.6250 | 0.8333 | 0.7143 | 6 |
| required_documents | 0.6667 | 0.5000 | 0.5714 | 4 |
| fees | 0.8571 | 1.0000 | 0.9231 | 6 |

Reported language breakdown:

| Language | Samples | Accuracy | Macro-F1 |
|---|---:|---:|---:|
| English | 10 | 0.8000 | 0.7708 |
| Nigerian Pidgin | 10 | 0.7000 | 0.6726 |

**Interpretation:** The test set contains only 20 examples, so these results should not be treated as proof of production-level performance. Re-run evaluation and confirm the metrics file before submitting the results.

## 14. Hugging Face Training Workflow and Actual Execution Status

### Prepared workflow

The original README identifies the following:

- Model: `distilbert-base-uncased`.
- Training workflow: `scripts/train_hf_transformer.py`.
- Workflow/configuration wrapper: `app/classification/hf_classifier.py`.
- Intended learning rate: `2e-5`.
- Batch size: `8`.
- Epochs: `3`.
- Maximum sequence length: `128`.
- Seed: `42`.
- Selection metric: macro-F1.

### Execution status

The original README states that the workflow was prepared but not executed in the original environment. It also states that no fine-tuned Hugging Face checkpoint was produced there.

Therefore, do not claim that DistilBERT has been fine-tuned or compared with the baseline until the training has actually been run and its checkpoint and evaluation results have been saved.

### Training environment

A compatible Colab/GPU environment may be used. Install the required training packages and follow the actual script instructions:

```bash
pip install torch transformers datasets accelerate scikit-learn joblib pypdf pytest
```

Then, if the script exists:

```bash
PYTHONPATH=. python scripts/train_hf_transformer.py
```

Check the script's output path and save the resulting checkpoint and training configuration in the repository.

## 15. Retrieval and Top-Three Evidence Selection

The original README identifies `app/retrieval/engine.py` as the retrieval component.

The documented workflow is:

- Input: user question and, where available, predicted intent.
- Corpus: processed bursary passages.
- Method: lexical overlap scoring with intent-aware boosts and document/section heuristics.
- Output: up to three passages, an evidence trace, amendment information, and an evidence-sufficiency indicator.

Passage metadata is intended to support traceability, including document ID, title, section, page range, and source filename.

Confirm the implementation and test results before describing retrieval as fully validated.

## 16. Amendment Handling and Cross-Document Retrieval

The source relationship described in the original README is:

- `BUR-005` is a partial amendment of `BUR-001`.
- The amendment is effective from 2025-02-01.

The intended behaviour is to prioritise the amended rule where the amendment changes an earlier rule, while retaining non-conflicting information from the original notice. The retrieval system is also intended to retrieve evidence from more than one document when a question requires it.

The amendment must not be treated as replacing every section of the earlier notice. Verify the amendment logic and relevant tests before claiming that all amendment cases are handled correctly.

## 17. Grounded Answer Generation, Citations and Abstention

The original README identifies `app/generation/generator.py` as the response-generation component.

The intended behaviour is to:

- Use retrieved passages as the basis for answers.
- Include source citations for material claims.
- Avoid inventing bursary rules, dates, fees, or requirements.
- Abstain when the retrieved evidence is insufficient.
- Direct users to an appropriate official channel when the project documents cannot answer a question.

Citations and abstention should be checked against the actual generated responses and evaluation cases.

## 18. English and Nigerian Pidgin Support

CampusDesk AI is designed to accept questions and return responses in:

- English (`en`)
- Nigerian Pidgin (`pcm`)

The original README describes lightweight language-detection heuristics and paired English/Pidgin examples in the intent dataset. The response language should remain consistent with the user's selected or detected language.

Test both languages across all four intent categories. Do not assume that bilingual support is accurate merely because examples exist in both languages.

## 19. Voice Input, Transcription and Editable Transcript Workflow

The original README identifies `app/voice/audio.py` as the voice component and describes it as simulated.

The documented workflow is:

1. A voice transcript or audio-path reference is passed to the transcription interface.
2. The returned transcript can be reviewed and edited as text before submission.
3. The edited text is sent through the normal question-answering workflow.
4. The text-to-speech interface returns simulated audio metadata for the generated response.

**Limitation:** The original README states that no production automatic speech-recognition (ASR) or text-to-speech (TTS) model is bundled. The voice components are interface-level/simulated wrappers for offline testing, not a complete live voice service.

## 20. Evaluation Methodology and Actual Results

### Automated tests

The original README reports the following result:

```bash
PYTHONPATH=. python -m pytest
```

Reported result: **55 passed**.

Re-run the tests in the current repository checkout and update this section if the result differs.

### End-to-end bilingual evaluation

The original README identifies:

- Evaluation runner: `app/evaluation/e2e_eval.py`
- Report: `data/evaluation/e2e_evaluation_report.json`
- Scenario set: 12 bilingual scenario pairs, giving 24 prompts, plus four voice test records.

Reported results:

| Metric | Reported result |
|---|---:|
| Retrieval recall@3 | 79.17% (19/24) |
| Supported answers | 83.33% (20/24) |

The original README also describes bilingual consistency and unknown-question handling as tested. Confirm the underlying report, expected facts, passage IDs, voice records, and failure-case analysis before presenting these as final verified outcomes.

## 21. Test Execution Instructions

Run the test suite from the repository root:

```bash
PYTHONPATH=. python -m pytest
```

Examples of individual test commands, if the named files exist:

```bash
PYTHONPATH=. python -m pytest tests/test_retrieval.py
PYTHONPATH=. python -m pytest tests/test_generation.py
```

Record the actual test output and resolve failing tests before submission.

## 22. Privacy and Data-Handling Considerations

The original project documentation describes the following safeguards:

- The project uses synthetic bursary materials and a synthetic labelled intent dataset.
- Real student personal records should not be added to the project corpus or logs.
- The baseline and test workflow are intended to run locally without requiring external API calls.
- The voice components are simulated wrappers and are not described as sending audio to third-party services by default.
- Secrets and credentials must not be committed to GitHub.
- Source reuse permissions should be recorded in the source manifest.

Do not upload real student information, passwords, API keys, or private documents to the public repository.

## 23. Known Limitations and Outstanding Work

The original README identifies these limitations and outstanding items:

- No baseline training notebook (`.ipynb`) was included in the repository described by the original README.
- The DistilBERT workflow was prepared but not executed in that environment; no fine-tuned checkpoint was reported.
- TF-IDF was the only trained classifier checkpoint reported as included.
- Voice transcription and speech synthesis were simulated, not production integrations.
- The reported end-to-end retrieval recall@3 was 79.17%, meaning some prompts did not retrieve the expected evidence in the top three.
- A complete technical report remained outstanding.
- A deployed web UI/API was not included; the documented interface was a Python orchestrator.

Before final submission, check each item against the current repository and update the status honestly. In particular, complete the required transformer training and same-test-set model comparison if these are mandatory in the assignment brief.

## 24. Reproducibility Instructions

From a clean environment, create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run tests:

```bash
PYTHONPATH=. python -m pytest
```

Run end-to-end evaluation, if the script exists:

```bash
PYTHONPATH=. python app/evaluation/e2e_eval.py
```

Optionally regenerate processed documents, if the ingestion module exists:

```bash
PYTHONPATH=. python -m app.ingestion.pipeline
```

The original README reported 55 passing tests, 24 end-to-end prompts, retrieval recall@3 of 79.17%, and supported answers of 83.33%. These are previously reported values, not a guarantee that a fresh run will produce identical results.

## 25. Example Questions and Demonstration Workflow

### Example questions in English

- What are the eligibility requirements for applying for a bursary?
- When does the bursary application portal close?
- What supporting documents are required for a successful bursary application?
- How can applicants check the status of their bursary applications?

### Example questions in Nigerian Pidgin

- Wetin person need to qualify for bursary?
- When bursary application go close?
- Which documents person need to submit for bursary application?
- How person go take check the status of e bursary application?

### Demonstration example

If the documented orchestrator is present, run:

```bash
PYTHONPATH=. python - <<'PY'
from app.ui.interface import CampusDeskUI

ui = CampusDeskUI()

queries = [
    "What are the eligibility requirements for applying for a bursary?",
    "Wetin person need to qualify for bursary?",
    "What supporting documents are required for a successful bursary application?",
]

for query in queries:
    result = ui.process_query(query)
    generation = result["generation"]

    print("---")
    print("Question:", query)
    print("Intent:", result["intent"])
    print("Language:", generation["language"])
    print("Answer:", generation["response"])
    print("Citations:", generation["citations"])
PY
```

For a voice-style demonstration, use the simulated transcription interface or call the orchestrator with its audio option, if supported by the current implementation. Explain clearly during the demonstration that the voice components are simulated.

---

## Final submission reminder

A README explains the project; it does not replace the required implementation, model files, source documents, evaluation evidence, technical report, or project demonstration. Make sure the files required by the assignment are actually present in the repository, and distinguish completed work from prepared or simulated features.

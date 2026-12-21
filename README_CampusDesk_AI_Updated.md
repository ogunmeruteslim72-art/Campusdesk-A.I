# CampusDesk AI

**A bilingual campus bursary helpdesk prototype (English and Nigerian Pidgin)**

CampusDesk AI is a document-grounded helpdesk prototype for the fictional **Federal University of Aderin**. It helps students ask bursary questions, identifies the type of enquiry, retrieves relevant passages from a collection of bursary notices, and returns an answer with source references. When the available notices do not support an answer, the system is designed to say so rather than guess.

> **Project status:** The repository includes a working TF-IDF + Logistic Regression baseline, document retrieval and response components, an evaluation suite, and a prepared Hugging Face DistilBERT training workflow. The DistilBERT workflow has **not yet been executed** and no fine-tuned transformer checkpoint is currently included. Voice processing is simulated for offline testing; production speech recognition and speech synthesis are not included. These distinctions are important when presenting the project.

---

## Submission requirement status

This section compares the project information currently documented in this README with the requirements in the **Generative AI with Hugging Face Capstone Project** brief. It is a progress record, not a claim that every item has been completed or independently verified.

| Capstone requirement | Current status based on the project information available |
|---|---|
| At least eight permitted notices in two formats, with source metadata | Eight source records are documented (PDF and CSV). Verify that all eight files and the complete permission manifest are present in the repository. |
| At least 120 bilingual labelled requests across four intents | A 120-example dataset and family-level split are documented. Verify the dataset and split report in the repository. |
| TF-IDF + Logistic Regression baseline | A trained baseline checkpoint and test metrics are documented. Re-run evaluation before submission. |
| Fine-tuned Hugging Face encoder | **Outstanding:** the DistilBERT workflow is prepared, but the supplied project record says it has not been executed and no fine-tuned checkpoint is available. |
| Same held-out test set and model comparison | **Incomplete:** the baseline result is documented, but the transformer result and a valid comparison are not yet available. |
| Top-three evidence retrieval and intent trace | Implemented according to the supplied project README; verify with a clean run and saved traces. |
| Grounded answers, citations, multi-source questions and amendment handling | Implemented according to the supplied project README; verify against the capstone acceptance scenarios. |
| English and Nigerian Pidgin typed questions | Documented as supported; verify all held-out bilingual pairs. |
| Voice questions in both languages, editable transcript and four voice records | **Partly complete:** voice wrappers are simulated. Verify that four complete records exist. This is not production speech recognition or synthesis. |
| 12 held-out bilingual scenario pairs (24 prompts) | An evaluation report is documented. Verify gold answers, passage IDs, actual outputs and per-case scores. |
| Required evaluation counts and failure analysis | **Needs verification:** confirm denominators, confusion matrix, unknown-handling counts, bilingual consistency and three traced failures against the brief. |
| Runnable application and README | **Partly complete:** a Python orchestrator is documented, but the supplied project record says there is no deployed web interface. Provide a clean, reproducible demo route (local Gradio or runnable Colab) and test it. |
| Two-to-four-page technical report | **Outstanding:** write the report, including the design choice, classifier comparison, three failures, privacy note and one observed trade-off. |
| Eight-minute live defence | Prepare and rehearse the architecture, unseen bilingual/voice question, citations, missing-fact handling and failure explanation. |

**Submission rule:** Do not mark an item as complete merely because it is described here. Keep only claims that can be demonstrated from repository files, a reproducible command, saved model artefacts or evaluation records. Update this table after each outstanding item has been completed and checked.

---

## Contents

1. [Project overview](#1-project-overview)
2. [Objectives and users](#2-objectives-and-users)
3. [Features](#3-features)
4. [System architecture](#4-system-architecture)
5. [Repository structure](#5-repository-structure)
6. [Technology and models](#6-technology-and-models)
7. [Installation](#7-installation)
8. [Run the application workflow](#8-run-the-application-workflow)
9. [Document collection and provenance](#9-document-collection-and-provenance)
10. [Intent dataset and classification](#10-intent-dataset-and-classification)
11. [Retrieval, amendments and answer generation](#11-retrieval-amendments-and-answer-generation)
12. [Voice workflow and privacy](#12-voice-workflow-and-privacy)
13. [Testing and evaluation](#13-testing-and-evaluation)
14. [Hugging Face training workflow](#14-hugging-face-training-workflow)
15. [Known limitations and work remaining](#15-known-limitations-and-work-remaining)
16. [Demonstration questions](#16-demonstration-questions)
17. [Project defence guide](#17-project-defence-guide)

---

## 1. Project overview

Students may find it difficult to locate accurate bursary information when requirements are spread across several notices or when an earlier notice has been amended. CampusDesk AI provides one place to ask questions about bursary deadlines, eligibility, required documents and fees.

The prototype uses a collection of synthetic bursary documents created for this project. It does not represent an official service of a real university, and its sample notices must not be treated as real bursary policy.

## 2. Objectives and users

### Objectives

- Accept bursary questions in English and Nigerian Pidgin.
- Classify enquiries into four intents: deadlines, eligibility, required documents and fees.
- Retrieve relevant evidence from the project notice collection.
- Give priority to a newer amendment where it changes an earlier rule.
- Produce answers grounded in retrieved passages and show supporting citations.
- Abstain when the available evidence does not support an answer.
- Provide a simulated voice workflow for offline demonstration.
- Evaluate the classifier and the end-to-end question-answering workflow.

### Intended users

- Prospective and current students seeking bursary information.
- Student-support or helpdesk staff exploring an AI-assisted information service.
- Project assessors reviewing the system's design, implementation and evaluation.

## 3. Features

| Feature | Current implementation |
|---|---|
| PDF and CSV ingestion | Extracts and prepares source content for indexing |
| Bilingual intent dataset | 120 labelled English and Nigerian Pidgin examples |
| Baseline classifier | Trained TF-IDF + Logistic Regression checkpoint |
| Transformer experiment | DistilBERT training workflow prepared; training still needs to be run |
| Evidence retrieval | Intent-aware lexical retrieval with top-three passage selection |
| Amendment handling | Uses source metadata to prioritise the declared partial amendment |
| Answer generation | Produces English or Nigerian Pidgin responses from retrieved evidence |
| Evidence citations | Returns source and passage information for inspection |
| Safe abstention | Avoids presenting unsupported information as fact |
| Voice workflow | Simulated STT/TTS interfaces for offline testing |
| Automated tests | Test suite is reported as 55 passing tests in the supplied project record |
| End-to-end evaluation | Evaluation material for 12 bilingual scenario pairs (24 prompts) and four voice-test records |

## 4. System architecture

The application follows this pipeline:

1. **Student input:** a typed question or a voice-workflow input.
2. **Speech-to-text path:** the simulated voice component supplies a transcript.
3. **Language and intent classification:** identifies English or Nigerian Pidgin and predicts one of the four enquiry categories.
4. **Notice retrieval:** searches the processed bursary passages.
5. **Evidence ranking:** ranks passages and selects up to three relevant results.
6. **Grounded response generation:** composes an answer using the retrieved evidence.
7. **Citation and evidence checks:** attaches source references and uses an abstention response when evidence is insufficient.
8. **Response delivery:** returns the answer in English or Nigerian Pidgin. The current voice output is simulated.

```mermaid
flowchart TD
    A[Student] --> B[Text or Voice Input]
    B -->|Voice path| C[Simulated Speech-to-Text]
    B -->|Text path| D[Language and Intent Classification]
    C --> D
    D --> E[Notice Retrieval]
    E --> F[Evidence Ranking: Top 3]
    F --> G[Grounded Response Generation]
    G --> H[Citation and Evidence Validation]
    H --> I[English or Nigerian Pidgin Response]
    I --> J[Student]

    K[Notice Corpus and Source Manifest] --> E
    L[Passage Index and Metadata] --> E
    M[TF-IDF Baseline Classifier] --> D
    N[Hugging Face Classifier Workflow] -. training experiment .-> D
    O[Evaluation and Testing] -. validates .-> D
    O -. validates .-> E
    O -. validates .-> G
    O -. validates .-> H
```

The Hugging Face workflow is shown as a training experiment because the supplied project record states that it has not yet produced a trained checkpoint. Do not describe it as the deployed classifier until training and evaluation have been completed.

## 5. Repository structure

The repository's documented layout is:

```text
campusdesk-ai/
├── README.md
├── requirements.txt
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
├── models/
│   └── classifiers/
│       └── tfidf_logistic_regression/
├── scripts/
│   └── train_hf_transformer.py
└── tests/
```

The tree above is a simplified description of the documented components, not a verified complete listing of every file currently on GitHub. Check the live repository before adding, removing or renaming paths in this diagram.

Some submission documents and generated artefacts may be present in additional repository folders. Check the actual GitHub file list before relying on a path shown in this overview.

### Main components

- `app/ingestion/` — PDF/CSV extraction, text parsing, passage creation and index preparation.
- `data/manifests/bursary_source_manifest.json` — document IDs, versions, dates, issuing authority, reuse permissions and amendment relationships.
- `data/processed/` — normalized source records, passages, intent dataset and split report.
- `app/classification/baseline.py` — baseline classifier training, evaluation, loading and prediction.
- `app/classification/hf_classifier.py` — Hugging Face transformer workflow configuration.
- `app/retrieval/engine.py` — intent-aware passage retrieval and evidence trace.
- `app/generation/generator.py` — bilingual evidence-grounded answer generation and abstention.
- `app/voice/audio.py` — simulated speech input/output interfaces.
- `app/ui/interface.py` — `CampusDeskUI` end-to-end orchestrator.
- `app/evaluation/e2e_eval.py` — bilingual end-to-end evaluation runner.
- `tests/` — automated tests for the main project components.

## 6. Technology and models

- **Language:** Python 3.
- **Runtime noted in the project record:** Python 3.12.
- **PDF processing:** `pypdf`.
- **Baseline machine learning:** scikit-learn, TF-IDF and Logistic Regression.
- **Model persistence and numerical processing:** `joblib` and `numpy`.
- **Validation:** `pytest`.
- **Configuration and data validation:** `python-dotenv` and `pydantic` (as listed in the project dependencies).
- **Transformer experiment:** Hugging Face Transformers with `distilbert-base-uncased`.

### Classifier status

| Model | Status | Recorded result |
|---|---|---|
| TF-IDF + Logistic Regression | Trained checkpoint included | Test accuracy: 0.7500; test macro-F1: 0.7189 |
| DistilBERT (`distilbert-base-uncased`) | Training workflow prepared; not yet run | No fine-tuned result or checkpoint available |

The baseline test set contains 20 examples, so its metrics should be interpreted cautiously. A small test set does not establish production-level performance.

## 7. Installation

Run commands from the repository root.

### Prerequisites

- Python 3.10 or later (Python 3.12 is the version noted in the project record).
- `pip`.
- `venv` (recommended).

### Create an environment and install dependencies

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

## 8. Run the application workflow

The current repository provides a Python orchestrator, not a deployed web server or production Gradio interface.

### Run a typed enquiry

```bash
PYTHONPATH=. python - <<'PY'
from app.ui.interface import CampusDeskUI

ui = CampusDeskUI()
result = ui.process_query(
    "When is the bursary application deadline?",
    include_audio=False
)

print("Intent:", result["intent"])
print("Answer:", result["generation"]["response"])
print("Citations:", result["generation"]["citations"])
PY
```

### Rebuild processed document data

```bash
PYTHONPATH=. python -m app.ingestion.pipeline
```

### Run the end-to-end evaluation

```bash
PYTHONPATH=. python app/evaluation/e2e_eval.py
```

If a command fails, check that the terminal is open in the repository root, the virtual environment is active and the dependencies installed successfully.

## 9. Document collection and provenance

The project record describes eight synthetic bursary source files:

| Document ID | Document | Version/date |
|---|---|---|
| BUR-001 | Bursary Eligibility Criteria and Requirements | v1.0 — 2024-09-01 |
| BUR-002 | Bursary Application Deadline and Submission Guidelines | v1.0 — 2024-09-30 |
| BUR-003 | Bursary Fees, Payment Instructions and Refund Policy | v1.0 — 2024-09-01 |
| BUR-004 | Bursary Application Document Checklist (CSV) | v1.1 — 2024-10-15 |
| BUR-005 | Amended Bursary Eligibility Criteria | v2.0 — 2025-02-01 |
| BUR-006 | Bilingual Bursary Application Guidelines | v1.0 — 2024-11-01 |
| BUR-007 | Bursary Selection Committee Decision Timeline | v1.0 — 2024-09-01 |
| BUR-008 | Bursary Recipient Handbook 2024/25 | v1.2 — 2024-10-01 |

The source manifest is documented at `data/manifests/bursary_source_manifest.json`. It records provenance details such as document identity, version, publication date, issuing authority, reuse permission and amendment relationships.

**Important:** These are synthetic project documents. The project record describes them as reusable with attribution. They must not be presented as official publications of a real university.

## 10. Intent dataset and classification

The intent dataset is documented at:

- `data/processed/intent_dataset.json`
- `data/processed/intent_dataset_report.json`

The dataset contains 120 labelled examples: 60 English and 60 Nigerian Pidgin. It covers four intents:

- `deadlines`
- `eligibility`
- `required_documents`
- `fees`

The documented family-level split uses seed `20260514` and contains 80 training, 20 validation and 20 test examples. The project report states that translations and close paraphrases are grouped by family to reduce leakage between splits.

### Baseline configuration

The included baseline uses:

- Word TF-IDF features with n-grams `(1, 2)`.
- Character `char_wb` TF-IDF features with n-grams `(3, 5)`.
- Logistic Regression with `C=1.0` and `max_iter=1000`.
- Validation macro-F1, followed by accuracy, for model selection.

Recorded baseline results:

| Split | Samples | Accuracy | Macro-F1 |
|---|---:|---:|---:|
| Validation | 20 | 1.0000 | 1.0000 |
| Test | 20 | 0.7500 | 0.7189 |

The perfect validation score and lower test score should be discussed honestly. The test set is small and the result suggests that generalisation needs further testing.

## 11. Retrieval, amendments and answer generation

The retrieval component uses the processed passage collection at `data/processed/passages.json`. It ranks passages using lexical overlap, intent-related boosts and document/section heuristics, then returns up to three passages with source metadata.

The source manifest declares `BUR-005` as a partial amendment of `BUR-001`, effective 2025-02-01. The retrieval workflow is intended to prioritize the amended rule where it conflicts with the older rule while preserving older information that the amendment does not change.

The answer generator uses the retrieved passages as evidence, attaches citations and abstains when the evidence is insufficient. A question that requires multiple documents should be answered from the combined evidence. A question not answered by the source collection should be identified as unknown rather than completed by guessing.

## 12. Voice workflow and privacy

The current voice module is a **simulation**, not a production speech-recognition or speech-synthesis service.

- The STT wrapper can accept a supplied transcript or audio-path input and return simulated transcript/confidence metadata.
- The transcript can be reviewed or corrected as text before it is passed to the normal query workflow.
- The TTS wrapper returns simulated audio metadata.
- No production ASR/TTS model is bundled in the supplied project record.

The project uses synthetic bursary documents and a synthetic intent dataset. The project record states that baseline queries are processed locally and that the simulated voice wrappers do not send audio to a third-party service by default. Do not add real student personal information, private recordings or secrets to the repository.

## 13. Testing and evaluation

### Automated tests

The project README supplied for review reports:

```bash
PYTHONPATH=. python -m pytest
```

Recorded result: **55 passed**. Re-run the command in the current repository before submission so the result reflects the final commit.

### End-to-end evaluation

The documented evaluation uses 12 bilingual scenario pairs (24 typed prompts) and four voice-test records. The supplied project record reports:

- Retrieval recall@3: **79.17% (19/24)**.
- Supported answers: **83.33% (20/24)**.
- Bilingual consistency: reported as checked across English and Nigerian Pidgin.
- Unknown handling: the abstention path is reported as tested.

These are the values stated in the supplied project README. Before final submission, inspect `data/evaluation/e2e_evaluation_report.json`, confirm the denominators and per-case judgements, and make sure the report is consistent with the capstone brief's scoring definitions. Do not change a metric simply to make it look better.

### Required evaluation evidence to retain

- Gold answers and required passage IDs for all 24 typed prompts.
- Actual system outputs for all 24 prompts.
- Per-case evidence recall and supported-answer judgements.
- Results for both classifiers on the same untouched test set.
- A labelled confusion matrix for the fine-tuned transformer.
- Four voice-test records showing intended wording, raw transcript, corrections and final answer.
- Three failure or fragile-case analyses, each linked to the component that caused it and a proposed fix.

## 14. Hugging Face training workflow

The repository documents the following training files:

- `app/classification/hf_classifier.py`
- `scripts/train_hf_transformer.py`

The intended model is `distilbert-base-uncased`. The documented settings are learning rate `2e-5`, batch size `8`, three epochs, maximum sequence length `128`, seed `42` and macro-F1 as the evaluation metric.

The training workflow has **not yet been run** according to the project record. To complete the model-comparison requirement:

1. Use Google Colab or another compatible environment.
2. Install the optional training dependencies:

   ```bash
   pip install torch transformers datasets accelerate scikit-learn joblib pypdf pytest
   ```

3. Make sure the repository and training data are available in the environment.
4. Run the training script from the repository root:

   ```bash
   PYTHONPATH=. python scripts/train_hf_transformer.py
   ```

5. Confirm that the fine-tuned checkpoint is actually created under the output path configured by the script.
6. Evaluate the transformer on the same untouched test split used by the baseline.
7. Save its macro-F1, per-intent results, labelled confusion matrix, model revision and training settings.
8. Update this README only after the run has completed and the checkpoint and metrics have been checked.

Do not claim that DistilBERT has been fine-tuned or compared successfully until these steps have been completed.

## 15. Known limitations and work remaining

The supplied project record identifies the following outstanding items:

1. **Transformer training:** the DistilBERT workflow is prepared but has not been executed; no fine-tuned checkpoint is included.
2. **Real voice support:** STT/TTS are simulated wrappers, not production speech models.
3. **User interface:** the repository currently provides a Python orchestrator and scripts, not a deployed web interface. The capstone brief allows a local Gradio app or runnable Colab demo, so a clear demo interface should be added or the assessor-approved demonstration route should be confirmed.
4. **Retrieval quality:** the recorded recall@3 is 79.17%, meaning some required evidence was not retrieved in the reported evaluation.
5. **Technical report:** the project record says the two-to-four-page technical report remains to be written by the student/team.
6. **Final verification:** re-run tests and evaluation after the final changes and retain the resulting outputs.

## 16. Demonstration questions

### English

- When is the bursary application deadline?
- What are the eligibility requirements for applying for a bursary?
- Which documents do I need to submit?
- How much is the bursary application fee?
- Does the latest notice change the earlier eligibility requirement?
- Is there information about a late appeal?

### Nigerian Pidgin

- When bursary application go close?
- Wetin person need to qualify for bursary?
- Which documents I need to submit?
- How much be the bursary application fee?
- The new notice change the old eligibility rule?
- Notice talk anything about late appeal?

For the defence, include at least one question requiring two notices and one question the document collection cannot answer. Open the cited passages and explain why the system answers or abstains.

## 17. Project defence guide

A clear eight-minute demonstration can follow the capstone brief:

- **First two minutes:** explain the problem, architecture, four intents and the baseline-versus-transformer experiment. Be clear that transformer training is still pending if it has not been completed.
- **Next four minutes:** run an unseen English or Nigerian Pidgin question, show the predicted intent, open the retrieved evidence and citations, and demonstrate how an amendment or missing fact is handled.
- **Final two minutes:** explain one observed failure, identify the stage responsible, and describe a targeted improvement.

Be prepared to explain:

- Why the project uses a TF-IDF baseline.
- What macro-F1 measures and why it is useful for four classes.
- Why family-level data splitting matters.
- How a newer amendment is distinguished from an older notice.
- How citations and abstention reduce unsupported answers.
- Why simulated voice support is not the same as real speech recognition.
- What the evaluation results do and do not prove.

---

## Project scope and disclaimer

CampusDesk AI is an educational prototype built around fictional bursary records. It is not an official university bursary portal and must not be used to make real funding or eligibility decisions.

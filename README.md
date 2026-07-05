# Indic Math Instruction Synthetic Factory

An enterprise-grade, automated LLM-in-the-loop synthetic data generation engine designed to scale high-quality mathematical reasoning and Chain-of-Thought (CoT) alignment datasets for Indic languages. Built with native structural schema enforcement via API configurations, this factory transforms raw English problem stems into verified, multi-lingual post-training payloads.

Developing high-signal regional language datasets is a core requirement for training foundational models across India and the Global South. This project establishes an end-to-end data pipeline with programmatic validation layers to isolate mathematical drift, eliminate formatting anomalies, and combat hallucinations at scale.

---

## 🏗️ Architecture & Core Workflow

The generation architecture enforces absolute data hygiene by running samples through three distinct components:

1. **Schema-Enforced Ingestion (`generator.py` & `prompt_templates.py`):** Feeds raw English seed problems into structured template frames. Utilizes the Google GenAI SDK's native `response_schema` config to force the foundational model to respond strictly within an explicit JSON format.
2. **Programmatic Data Curation (`validator.py`):** Runs programmatic sanity filters on the model output to evaluate quality:
   - **Structural Verification:** Checks for missing or corrupted keys within the object.
   - **Soft Numeric Validation:** Isolates character strings using regular expressions (`re.findall`) to cross-reference the model's calculated answer against the target ground truth key.
   - **Data Density Verification:** Automatically drops superficial explanations or low-signal responses below a minimum string character limit.
3. **Downstream Serialization (`exporter.py`):** Normalizes schemas across all batches, casts column arrays into unified text objects to satisfy PyArrow typing constraints, and exports the collection into high-throughput formats.

---

## 🛠️ Tech Stack & Tooling

- **Core Runtime:** Python 3.10+
- **LLM Infrastructure:** Google GenAI SDK (`gemini-2.5-flash`) utilizing native JSON schema constraints
- **Data Wrangling:** `Pandas` (vectorized column operations) & `PyArrow` (binary data engine)
- **Data Serialization:** `Apache Parquet` (efficient columnar storage) & `JSONL` (JSON Lines format)
- **Telemetry & Flow Control:** `tqdm` (real-time progress tracking) and `python-dotenv`

---

## 📁 Repository Structure

```text
indic-math-synthetic-factory/
│
├── data/
│   ├── seed/                # Base English input math problem datasets
│   ├── generated/           # Historical logging cache of raw model strings
│   └── finalized/           # Curated, production-grade JSONL & Parquet outputs
│
├── src/
│   ├── __init__.py
│   ├── generator.py         # Interfaces with GenAI APIs for structured inference
│   ├── prompt_templates.py  # Defers structural instructions and rules
│   ├── validator.py         # Programmatic post-training evaluation and validation filters
│   └── exporter.py          # Data normalizer and binary storage writer
│
├── main.py                  # End-to-end pipeline orchestrator
├── generate_seed.py         # Helper script pulling math stems from Hugging Face GSM8K
├── requirements.txt         # Package dependency manifest
└── README.md                # Comprehensive system documentation

```

---

## ⚡ Setup & Quickstart

### 1. Initialize Workspace Environment

```bash
git clone [https://github.com/Surendra571/indic-math-synthetic-factory.git](https://github.com/Surendra571/indic-math-synthetic-factory.git)
cd indic-math-synthetic-factory

```

### 2. Configure Virtual Workspace

On Windows:

```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

```

### 3. Configure API Credentials

Create a `.env` file in the root directory:

```text
GEMINI_API_KEY=Create_your_API_KEY

```

### 4. Execute the Factory Pipeline

To pull base problems from GSM8K and trigger the automated generation cycle:

```bash
python generate_seed.py
python main.py

```

---

## 📊 Curation Pipeline Telemetry & Performance Metrics

The production-ready pipeline utilizes a pacing module to maximize token processing safety while fully respecting the free-tier API rate limits.

### Live Generation Logs:

```text
--- Initializing Indic Math Synthetic Factory ---
Loaded 5 seed samples for rate-limited testing.
Processing datasets: 100%|███████████████████████████████████████████████████| 5/5 [00:23<00:00,  4.60s/it]

[Success] Dataset successfully exported!
 -> data/finalized/indic_math_dataset.jsonl
 -> data/finalized/indic_math_dataset.parquet

Successfully curated 5 out of 5 samples.

```

### 🛡️ Programmatic Data Quality Safeguards:

* **Zero Schema Failures:** Enforcing `response_schema` at the API boundary eliminates downstream JSON parsing errors entirely.
* **Dynamic Math Filtering:** The soft regex numeric extractor ensures that even if the LLM adds localized conversational text (e.g., *"अंतिम उत्तर 14 है"*), the validation layer successfully isolates and checks the numeric answer against the source ground truth.
* **Data Serialization Hygiene:** Uniform column casting through `pandas` and `pyarrow` ensures seamless tokenization compatibility with downstream model training infrastructure.

```

---

This complete, standalone document maps perfectly to what engineering managers look for—it shows modular code practices, automated dataset quality validation, and a clear understanding of AI training data ecosystems. You are now all set to commit both of my projects to GitHub!

```
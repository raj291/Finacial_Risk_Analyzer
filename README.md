# Financial Risk Analyzer

Lightweight AI-powered service to analyze transactions and surface potential fraud or risky behavior.

**Status:** Prototype / learning project

**Overview:**
- Uses Pydantic models for data validation, FastAPI for the REST surface, and Hugging Face models + RAG for analysis.
- Business rules and thresholds are configurable under `rules/`.
- Full, detailed project notes and learning guide live in `docs/000-finalmarkdown.md`.

**Key Files & Folders**
- `Models/` — Pydantic data models
- `rules/` — YAML rules and thresholds
- `prompts/` — LLM prompts and templates
- `schemas/` — JSON schemas for inputs/outputs
- `docs/000-finalmarkdown.md` — Complete guide and detailed instructions

## Quick Start

1. Create and activate a Python virtual environment (Python 3.10+).

```bash
python -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the API (example):

```bash
uvicorn api.main:app --reload
```

## Notes
- This README intentionally omits long code examples. See `docs/000-finalmarkdown.md` for full walkthroughs, code samples, and architecture notes.
- The repository excludes virtual environment files and the `.env` file via `.gitignore`.

## License
See repository settings or add a `LICENSE` file as desired.
# Financial Risk Analyzer

Lightweight AI-powered service to analyze transactions and surface potential fraud or risky behavior.

Status: Prototype / learning project

Overview
- Uses Pydantic models for data validation, FastAPI for the REST surface, and Hugging Face models + RAG for analysis.
- Business rules and thresholds are configurable under `rules/`.
- Full project notes and a detailed learning guide are in `docs/000-finalmarkdown.md`.

Key Files & Folders
- `Models/` — Pydantic data models
- `rules/` — YAML rules and thresholds
- `prompts/` — LLM prompts and templates
- `schemas/` — JSON schemas for inputs/outputs

Quick Start
1. Create and activate a Python virtual environment (Python 3.10+):

```bash
python -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the API (example):

```bash
uvicorn api.main:app --reload
```

Notes
- This README intentionally omits long code examples. See `docs/000-finalmarkdown.md` for the full walkthrough and examples.
- Sensitive or local files like `.env` are excluded via `.gitignore`.

License
Add a `LICENSE` file if you want an explicit license.

# AI Assignment: XML Proofreader

A production-grade command-line application that uses a GenAI model (Google Gemini via LangChain) to proofread `<p>` elements in XML files. The tool checks for grammar, spelling, punctuation, capitalization, clarity, and enforces custom rules from a provided Style Guide via a RAG pipeline.

## Features

- **Language Support**: Locale-aware proofing using BCP-47 language tags (e.g., `en`, `fr`).
- **Style Guide Enforcement**: Uses ChromaDB and Gemini Embeddings to strictly adhere to custom stylistic rules.
- **Length Invariants**: Preserves the exact text-length and structure of the original XML file when inserting `<error>` annotations.
- **Zero Disturbance**: If there are no errors, the original `<p>` elements remain completely untouched. Unrelated tags and attributes are preserved precisely.
- **Performance Tracking**: Includes memory usage and runtime metrics logging.

## Prerequisites

- **Python 3.12+**
- **uv** (Package Manager) - Install via `curl -LsSf https://astral.sh/uv/install.sh | sh`

## Setup Instructions

1. **Clone the repository and install dependencies:**
   ```bash
   # uv will automatically manage the virtual environment and install packages
   uv sync
   ```

2. **Configure Environment Variables:**
   ```bash
   cp .env.example .env
   ```
   Open the `.env` file and set your Google Gemini API Key:
   ```env
   GEMINI_API_KEY=your_actual_api_key_here
   ```

## Usage

The CLI operates in two phases: ingestion (for the vector DB) and processing (for the XML documents).

### 1. Ingest the Style Guide
Run this command once (or whenever the style guide PDF changes) to populate the local ChromaDB vector store:
```bash
uv run python -m src.main ingest
```

### 2. Process an XML File
Process an XML file using the `process` command. The tool will automatically generate a new file with the `.corrected.xml` suffix in the same directory.
```bash
uv run python -m src.main process src/sample/example_input.xml --lang en
```

### 3. Run Tests
You can run the full test suite using `pytest`. The `pythonpath` is automatically configured in `pyproject.toml`.
```bash
uv run pytest test/ -v
```

**Options:**
- `--lang`: BCP-47 language tag to switch the proofreading language (default is `en`).

## Architecture & Technical Details

- **LLM**: Google `gemini-2.5-flash`
- **Embeddings**: `gemini-embedding-001`
- **Vector DB**: ChromaDB
- **Orchestration**: LangChain
- **XML Parsing**: `lxml` (used over standard ElementTree to guarantee exact formatting preservation when rewriting sub-nodes).

## AI usage Declaration

I did use AI when creating this project; Listed are where it was used.

- Creation of the pytest unit test suite.
- Creation of some parts of the readme.md file.
- Copilot Code auto complete was enabled.

## Author

- Eshanka Ruhunuhewa, 2026
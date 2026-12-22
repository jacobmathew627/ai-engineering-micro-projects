# AI Engineering Micro Projects

A collection of small, hands-on Python projects focused on practical software engineering building blocks used in AI applications.

The projects emphasise readable functions, input validation, edge-case handling, automated tests, and reproducible development.

## Projects

### 1. Text Cleaner
**File:** `src/text_cleaner.py`

Normalises whitespace in text:
- Removes leading and trailing whitespace.
- Replaces repeated spaces, tabs, and newlines with a single space.
- Rejects non-string inputs.

### 2. Text Chunker
**File:** `src/text_chunker.py`

Splits text into word-based chunks with configurable overlap:
- Controls chunk size and overlap in words.
- Normalises whitespace before splitting.
- Validates chunk size and overlap parameters.
- Useful for exploring how documents can be divided before retrieval in a RAG pipeline.

### 3. Cosine Similarity
**File:** `src/cosine_similarity.py`

Calculates cosine similarity between two numeric vectors:
- Uses the dot product and vector magnitudes.
- Supports list and tuple inputs.
- Validates dimensions and numeric values.
- Handles empty and zero vectors explicitly.

## Technology Stack

| Area | Technology |
|---|---|
| Language | Python 3.13+ |
| Testing | pytest |
| Test coverage | pytest-cov |
| Dependency management | uv |
| CI | GitHub Actions |
| Version control | Git and GitHub |

The utilities use the Python standard library; pytest and pytest-cov are development dependencies.

## Project Structure

```text
ai-engineering-micro-projects/
├── src/
│   ├── text_cleaner.py
│   ├── text_chunker.py
│   └── cosine_similarity.py
├── tests/
│   ├── test_text_cleaner.py
│   ├── test_text_chunker.py
│   └── test_cosine_similarity.py
├── .github/
│   └── workflows/
│       └── tests.yml
├── pyproject.toml
├── uv.lock
└── README.md
```

## Getting Started

### Prerequisites
- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)

### Clone the repository

```bash
git clone https://github.com/jacobmathew627/ai-engineering-micro-projects.git
cd ai-engineering-micro-projects
```

### Install development dependencies

```bash
uv sync --group dev
```

### Run the tests

```bash
uv run pytest
```

### Run tests with coverage

```bash
uv run pytest --cov=src --cov-report=term-missing
```

## Development Principles

- Keep each utility focused on one responsibility.
- Validate inputs and handle edge cases explicitly.
- Keep reusable logic separate from tests.
- Add tests for normal cases and invalid inputs.
- Use the CI workflow to run the test suite on pushes and pull requests.

## Author

**Jacob Mathew**

- [GitHub](https://github.com/jacobmathew627)
- [LinkedIn](https://www.linkedin.com/in/jacobmathew627/)

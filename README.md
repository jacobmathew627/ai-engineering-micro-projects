# AI Engineering Micro Projects

A collection of small, hands-on Python projects focused on developing practical software engineering skills for AI application development.

This repository is my learning space for building engineering fundamentals through incremental projects, with an emphasis on clean code, modular design, automated testing, and maintainable Python applications.

## Objectives

- Strengthen Python programming and software engineering fundamentals.
- Build modular and reusable application components.
- Practise input validation, error handling, and edge-case management.
- Write automated tests using pytest.
- Understand project structure and dependency management.
- Apply CI workflows to validate code changes.

## Projects

### 1. Text Cleaner

A Python utility for cleaning and normalising text input.

**Focus areas:**
- Text preprocessing and normalisation.
- Handling whitespace and formatting.
- Input validation.
- Reusable Python functions.
- Unit testing with pytest.

*Add the exact functionality and examples implemented in the source code.*

## Technology Stack

| Area | Technology |
|---|---|
| Language | Python |
| Testing | pytest |
| Test Coverage | pytest-cov |
| Dependency Management | uv |
| Project Configuration | pyproject.toml |
| CI/CD | GitHub Actions |
| Version Control | Git, GitHub |

## Project Structure

```text
ai-engineering-micro-projects/
│
├── src/
│   └── text_cleaner/
│
├── tests/
│
├── .github/
│   └── workflows/
│
├── pyproject.toml
├── uv.lock
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.13 or a compatible version supported by the project.
- uv package manager.
- Git.

### Clone the Repository

```bash
git clone https://github.com/jacobmathew627/ai-engineering-micro-projects.git

cd ai-engineering-micro-projects
```

### Install Dependencies

```bash
uv sync --all-groups
```

### Run Tests

```bash
uv run pytest
```

### Run Tests with Coverage

```bash
uv run pytest --cov
```

*Adjust these commands to match the dependency groups and pytest configuration in pyproject.toml.*

## Development Practices

This repository emphasises:

- Small, focused projects.
- Separation of application code and tests.
- Readable and maintainable Python code.
- Test-driven development where appropriate.
- Automated validation through GitHub Actions.
- Reproducible dependency management.

## Learning Roadmap

Planned areas of exploration:

- Python fundamentals and advanced language features.
- Text processing and data validation.
- API development with FastAPI.
- Asynchronous programming.
- Working with external APIs.
- Embeddings and semantic search.
- Retrieval-Augmented Generation (RAG).
- LLM integration and evaluation.
- Automated testing and CI/CD.

Projects will be added incrementally as they are implemented and tested.

## Author

**Jacob Mathew**

- GitHub: https://github.com/jacobmathew627
- LinkedIn: https://www.linkedin.com/in/jacobmathew627/

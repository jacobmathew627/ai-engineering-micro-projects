# AI Engineering Micro Projects

A hands-on repository for learning and applying **AI Engineering concepts through small, practical Python projects**.

The goal is to develop strong foundations in Python-based AI application development while following real-world software engineering practices such as modular code organization, automated testing, dependency management, and CI/CD.

## 🎯 Objectives

- Build practical Python applications through incremental projects.
- Develop clean, modular, and maintainable code.
- Practice writing automated tests using Pytest.
- Understand software development workflows and CI/CD.
- Gradually explore AI Engineering concepts and application development.

## 🧪 Current Project

### Text Cleaner

A Python micro-project focused on text processing and cleaning.

This project is part of an incremental approach to building reusable Python utilities and developing good software engineering practices.

*Refer to the source code and tests for the implemented functionality.*

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.13+ | Application development |
| Pytest | Automated testing |
| pytest-cov | Test coverage |
| uv | Python dependency and environment management |
| Git & GitHub | Version control |
| GitHub Actions | CI/CD automation |

## 📂 Project Structure

```text
ai-engineering-micro-projects/
│
├── .github/
│   └── workflows/       # GitHub Actions workflows
│
├── src/                 # Application source code
│
├── tests/               # Automated tests
│
├── pyproject.toml       # Project configuration
├── uv.lock              # Locked dependencies
└── .gitignore
```

## 🚀 Getting Started

### Prerequisites

- Python 3.13 or later
- uv package manager
- Git

### 1. Clone the repository

```bash
git clone https://github.com/jacobmathew627/ai-engineering-micro-projects.git
cd ai-engineering-micro-projects
```

### 2. Install dependencies

```bash
uv sync --group dev
```

### 3. Run automated tests

```bash
uv run pytest
```

### 4. Run tests with coverage

```bash
uv run pytest --cov
```

## ⚙️ Development Practices

This repository emphasizes:

- Modular Python project structure.
- Automated testing and test coverage.
- Dependency management and reproducible environments.
- Version control using Git.
- Continuous integration using GitHub Actions.

## 🌱 Roadmap

- Expand the collection with additional Python micro-projects.
- Explore text processing and NLP fundamentals.
- Introduce LLM API integrations.
- Experiment with embeddings and semantic search.
- Build practical Retrieval-Augmented Generation (RAG) applications.
- Explore AI application evaluation and reliability.

## 👨‍💻 Author

**Jacob Mathew**

B.Tech – Computer Science and Engineering (Artificial Intelligence)

[GitHub Profile](https://github.com/jacobmathew627)

---

*Learning AI Engineering through practical implementation, experimentation, and continuous improvement.*

# Text to Animation

A project to generate animations from text descriptions using SLM (Structured Language Models) and Manim.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

### Start the API server

```bash
python -m uvicorn src.api:app --reload
```

### Run tests

```bash
pytest tests/
```

## Project Structure

- `data/` - Example datasets
- `schema/` - JSON schema definitions
- `src/` - Main source code
- `tools/` - Utility scripts
- `tests/` - Unit tests
- `docker/` - Docker configuration

# Restaurant Reviews QA

A question-answering system for pizza restaurant reviews using LangChain and Ollama.

## Setup

1. Install dependencies:
```bash
pip install -r requirement.txt
```

2. Ensure Ollama is running with the required models:
```bash
ollama pull llama3.2
ollama pull mxbai-embed-large
```

3. Run the application:
```bash
python3 main.py
```

## Usage

Ask questions about pizza restaurant reviews. Type `q` to exit.

## Requirements

- Python 3.8+
- Ollama (for local LLM and embeddings)

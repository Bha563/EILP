# 🎓 EILP — Explain It Like a Professor

A multi-agent AI system that generates formal, viva-ready explanations for any topic — built with CrewAI, Groq, and Streamlit.

## What it does

Give it any topic (e.g. "binary search", "gradient descent", "OOP") and it produces:
- A rigorous, academically-structured explanation (definition → mechanism → example)
- Likely follow-up questions a professor would ask in a viva or oral exam

## How it works

Four agents run in sequence, each feeding into the next:

1. **Concept Extractor** — breaks the topic into core sub-concepts and prerequisites
2. **Depth Analyzer** — decides how rigorous/formal the explanation needs to be
3. **Formal Explainer** — writes the actual structured explanation
4. **Gap Checker** — reviews it and generates likely follow-up viva questions

## Tech stack

- [CrewAI](https://www.crewai.com/) — multi-agent orchestration
- [Groq](https://groq.com/) (llama-3.3-70b-versatile) — LLM inference
- [Streamlit](https://streamlit.io/) — frontend

## Running it locally

```bash
git clone https://github.com/Bha563/EILP.git
cd EILP
python -m venv venv
venv\Scripts\activate
pip install crewai crewai-tools litellm==1.77.7 python-dotenv streamlit
```

Create a `.env` file with:

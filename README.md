# E-commerce Recommendation Agent

An explainable shopping assistant that ranks products against a customer brief — budget, category, must-have features — and says why each pick fits.

Built by **Merhan Mahmoud** — Agentic AI Engineer (Python, LangChain, RAG, n8n, OpenAI API), based in 6th of October, Egypt.

## Features
- Hard filters: budget, category, in-stock only
- Weighted scoring for rating, features, and price fit
- Human-readable reason for every recommendation
- Arabic size/colour synonym handling for common requests
- Catalog-agnostic: load products from JSON/CSV in production

## Run the demo
```bash
python3 app.py
```

## Run the tests
```bash
python3 -m pytest tests/ -q
```

## Design notes
- **Offline-first:** the demo runs with the Python standard library only, so anyone can clone and run it in seconds. Production swaps (LLM, APIs, databases) are isolated behind small functions.
- **Explainable:** outputs carry scores, reasons, or citations instead of opaque answers.
- **Human in the loop:** risky or low-confidence cases are flagged for a person rather than silently automated.

## Tech
Python 3.10+ · standard library · pytest-compatible tests

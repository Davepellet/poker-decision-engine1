# Poker Decision Support Engine

This project is a poker **decision-support and training engine** that provides
position-aware recommendations with explanations and confidence indicators.

## What it does
- Evaluates hand strength by position
- Provides recommended actions (fold / call / raise)
- Explains reasoning in human-readable terms
- Designed for educational, review, and simulation purposes

## What it does NOT do
- No real-time table integration
- No automation or scraping
- No opponent tracking
- No solver execution during play

## Tech Stack
- Python (FastAPI)
- Simple HTML / JavaScript frontend

## Run locally
```bash
venv\Scripts\activate
python -m uvicorn app.main:app --reload --app-dir backend

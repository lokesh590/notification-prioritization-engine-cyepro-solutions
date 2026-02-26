# Cyepro Notification Prioritization Engine

AI-Native Notification Prioritization Engine built using FastAPI.

## Features

- Duplicate Detection (Exact)
- Alert Fatigue Control (Rate Limiting)
- Priority-Based Classification (NOW / LATER / NEVER)
- Modular Decision Engine Design
- Explainable Decisions

## Tech Stack

- Python 3.10
- FastAPI
- Uvicorn

## How to Run

1. Create virtual environment
2. Install dependencies:
   pip install fastapi uvicorn pydantic
3. Run:
   uvicorn app.main:app --reload
4. Open:
   http://127.0.0.1:8000/docs

## Decision Flow

1. Duplicate Check
2. Alert Fatigue Check
3. Priority Evaluation
4. Final Decision

---

Built for Cyepro AI-Native Solution Crafting Test.
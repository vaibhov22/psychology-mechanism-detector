# Psychological Mechanism Detector (v1)

An end-to-end machine learning system that detects psychological mechanisms
from first-person text and suggests reflective techniques.

## Features
- Multi-label ML model (TF-IDF + Logistic Regression)
- Loop engine for mechanism-based decisions
- Technique engine for targeted responses
- FastAPI backend with local web interface

## How to Run (Local)
```bash
pip install -r requirements.txt
uvicorn src.app:app --reload

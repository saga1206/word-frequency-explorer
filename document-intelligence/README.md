# Document Intelligence System

An end-to-end NLP pipeline for text classification: custom text preprocessing, a fine-tuned transformer model, and a real-time inference API — built as a document intelligence system for automated text categorization.

## Architecture

```
Raw Text → Preprocessing → Fine-tuned DistilBERT → FastAPI Microservice → JSON prediction
```

## Components

**1. Preprocessing pipeline**
Custom tokenization, stopword filtering (English + Hinglish), junk/noise removal, and lexical analysis — built and validated on real-world unstructured chat data (see `word-frequency-explorer/`). This forms the text-cleaning foundation the classification model builds on.

**2. Fine-tuned transformer model**
`distilbert-base-uncased` fine-tuned on AG News for 4-class document classification (World / Sports / Business / Sci-Tech), using HuggingFace `transformers` + `datasets` + `Trainer`. Achieved 90.3% accuracy and 0.903 weighted F1 on a held-out test set of 1000 samples (per-class F1 ranging from 0.86 to 0.97 — see `eval_report.md`). Training notebook: `finetune_distilbert.ipynb`.

**3. Evaluation report**
Full precision/recall/F1 breakdown per class plus a confusion matrix — see `eval_report.md` and `confusion_matrix.png`.

**4. Real-time inference API**
FastAPI microservice (`app.py`) exposing a `/predict` endpoint that returns a predicted label and confidence score in real time. Interactive docs auto-generated at `/docs`.

**5. Containerized deployment**
Dockerfile included for reproducible deployment.

## Tech Stack

Python, PyTorch, HuggingFace Transformers & Datasets, scikit-learn, FastAPI, Docker, NLTK, Matplotlib

## How to Run

### 1. Train the model (Colab, GPU recommended)
Open `finetune_distilbert.ipynb` in Google Colab, set runtime to T4 GPU, run all cells. Downloads `model.zip`, `eval_report.md`, and `confusion_matrix.png`.

### 2. Set up locally
```bash
unzip model.zip -d model/
pip install -r requirements.txt
```

### 3. Run the API
```bash
uvicorn app:app --reload --port 8000
```
Visit `http://127.0.0.1:8000/docs` to test `/predict` interactively.

### 4. Example request
```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"text": "The stock market rallied today after the Fed announcement."}'
```
Response:
```json
{"label": "Business", "confidence": 0.97}
```

### 5. Run with Docker
```bash
docker build -t doc-intelligence-api .
docker run -p 8000:8000 doc-intelligence-api
```

## Future Scope

- Fine-tune on domain-specific documents (e.g., support tickets, contracts) instead of news
- Add batch inference endpoint
- Model versioning + MLflow tracking
- Deploy to cloud (AWS EC2 / ECS) with CI/CD

## Author

Sagar Kumar Singh

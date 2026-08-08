"""
Document Intelligence API
Serves the fine-tuned DistilBERT model for real-time text/document classification.

Run locally:
    uvicorn app:app --reload --port 8000

Then open http://127.0.0.1:8000/docs for the interactive Swagger UI.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

MODEL_DIR = "./model"  # put the unzipped model folder from Colab here

app = FastAPI(
    title="Document Intelligence API",
    description="Real-time inference API for a fine-tuned DistilBERT document classifier.",
    version="1.0.0",
)

# Loaded once at startup, kept in memory for fast inference
tokenizer = None
model = None


@app.on_event("startup")
def load_model():
    global tokenizer, model
    try:
        tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
        model = AutoModelForSequenceClassification.from_pretrained(MODEL_DIR)
        model.eval()
        print("Model loaded successfully.")
    except Exception as e:
        print(f"WARNING: could not load model from {MODEL_DIR}: {e}")


class PredictRequest(BaseModel):
    text: str


class PredictResponse(BaseModel):
    label: str
    confidence: float


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": model is not None}


@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    if model is None or tokenizer is None:
        raise HTTPException(status_code=503, detail="Model not loaded. Check server logs.")

    if not req.text or not req.text.strip():
        raise HTTPException(status_code=400, detail="`text` field cannot be empty.")

    inputs = tokenizer(req.text, return_tensors="pt", truncation=True, padding=True, max_length=128)
    inputs.pop("token_type_ids", None)  # DistilBert doesn't accept this kwarg

    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.nn.functional.softmax(outputs.logits, dim=-1)
        confidence, pred_id = torch.max(probs, dim=-1)

    label = model.config.id2label[pred_id.item()]
    return PredictResponse(label=label, confidence=round(confidence.item(), 4))
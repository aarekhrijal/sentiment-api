from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI()

# Load the sentiment analysis pipeline
sentiment_model = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

class TextInput(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Sentiment Analysis API is running"}

@app.post("/predict")
def predict_sentiment(input: TextInput):
    result = sentiment_model(input.text)
    return {
        "text": input.text,
        "sentiment": result[0]["label"],
        "confidence": round(result[0]["score"], 4)
    }
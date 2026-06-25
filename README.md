# Sentiment Analysis API

A REST API for sentiment analysis built with FastAPI and DistilBERT.

## Live API
https://web-production-d67eda.up.railway.app

## API Endpoints

- `GET /` — Health check
- `POST /predict` — Predict sentiment

## Example Request
```json
{
  "text": "This product is amazing!"
}
```

## Example Response
```json
{
  "text": "This product is amazing!",
  "sentiment": "POSITIVE",
  "confidence": 0.9998
}
```

## Tech Stack
- FastAPI
- Hugging Face Transformers
- DistilBERT
- Railway (deployment)

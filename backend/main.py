from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import re
from pathlib import Path

app = FastAPI()

# get parent directory path
BASE_DIR = Path(__file__).resolve().parent.parent

# load model
model = pickle.load(open(BASE_DIR / "model.pkl", "rb"))
vectorizer = pickle.load(open(BASE_DIR / "vectorizer.pkl", "rb"))

def clean_text(text):
    return re.sub(r"^[A-Z\s,]+\([^)]+\)\s*-\s*", "", text)

class News(BaseModel):
    title: str = ""
    text: str

@app.post("/predict")
def predict(news: News):
    cleaned = clean_text(news.text)
    content = news.title + " " + cleaned
    vec = vectorizer.transform([content])
    pred = model.predict(vec)[0]

    return {
        "prediction": "Fake News" if pred == 0 else "Real News"
    }
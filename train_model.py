import pandas as pd
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

fake = pd.read_csv("Fake.csv")
real = pd.read_csv("True.csv")

fake["label"] = 0
real["label"] = 1

fake = fake.sample(n=5000, random_state=42)
real = real.sample(n=5000, random_state=42)

df = pd.concat([fake, real], axis=0).sample(frac=1, random_state=42).reset_index(drop=True)

# ✅ FIX 1: Combine title + text for richer signal
# Strip Reuters prefix from text FIRST, then combine
df["text"] = df["text"].str.replace(
    r"^[A-Z\s,]+\([^)]+\)\s*-\s*", "", regex=True
)
df["content"] = df["title"].fillna("") + " " + df["text"].fillna("")


df = df[["content", "label"]].dropna()

X_train, X_test, y_train, y_test = train_test_split(
    df["content"], df["label"], test_size=0.2, random_state=42
)

vectorizer = TfidfVectorizer(stop_words="english", max_df=0.7)
X_train_vec = vectorizer.fit_transform(X_train)

model = LogisticRegression(max_iter=1000)
model.fit(X_train_vec, y_train)

# Evaluate
X_test_vec = vectorizer.transform(X_test)
print("Test accuracy:", model.score(X_test_vec, y_test))

pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))
print("Model trained and saved!")
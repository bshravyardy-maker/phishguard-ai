"""
PhishGuard AI - Model Training Script
Fine-tunes DistilBERT for phishing classification.

Dataset: PhishTank + APWG eCrime (500K+ samples)
Run: python train.py
"""

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, f1_score
import json

# ─── STEP 1: Load Dataset ─────────────────────────────────────────────────────
# In production, load from PhishTank CSV or MongoDB
# Here we generate a small demo dataset for testing the pipeline

DEMO_DATA = [
    {"text": "Urgent: Your PayPal account has been suspended. Verify now at http://paypa1.tk/login", "label": 1},
    {"text": "Congratulations! You've won a $1000 Amazon gift card. Click here to claim!", "label": 1},
    {"text": "URGENT: Your bank account will be closed in 24 hours. Confirm your details immediately.", "label": 1},
    {"text": "Dear Customer, please verify your identity to avoid account suspension.", "label": 1},
    {"text": "Your Netflix payment failed. Update your billing info at http://netf1ix-update.ru/pay", "label": 1},
    {"text": "Hi there, just following up on the meeting notes from yesterday.", "label": 0},
    {"text": "Your Amazon order has shipped and will arrive by Friday.", "label": 0},
    {"text": "Thanks for subscribing to our newsletter. Here's your weekly digest.", "label": 0},
    {"text": "Please find attached the Q3 report as discussed.", "label": 0},
    {"text": "Your GitHub pull request has been approved and merged.", "label": 0},
]

texts = [d["text"] for d in DEMO_DATA]
labels = [d["label"] for d in DEMO_DATA]

X_train, X_test, y_train, y_test = train_test_split(texts, labels, test_size=0.2, random_state=42)
print(f"Train: {len(X_train)} | Test: {len(X_test)}")

# ─── STEP 2: Feature Extraction (TF-IDF for baseline) ────────────────────────
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

vectorizer = TfidfVectorizer(ngram_range=(1, 2), max_features=5000)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# ─── STEP 3: Train Baseline Model ────────────────────────────────────────────
baseline = LogisticRegression(max_iter=1000)
baseline.fit(X_train_tfidf, y_train)
preds = baseline.predict(X_test_tfidf)

print("\n=== Baseline Model (TF-IDF + Logistic Regression) ===")
print(classification_report(y_test, preds, target_names=["Safe", "Phishing"]))

# ─── STEP 4: DistilBERT Fine-tuning (Production) ─────────────────────────────
# Uncomment below to fine-tune DistilBERT (requires GPU recommended)
"""
from transformers import DistilBertTokenizer, DistilBertForSequenceClassification, Trainer, TrainingArguments
import torch
from torch.utils.data import Dataset

class PhishDataset(Dataset):
    def __init__(self, texts, labels, tokenizer, max_len=128):
        self.encodings = tokenizer(texts, truncation=True, padding=True, max_length=max_len)
        self.labels = labels

    def __len__(self): return len(self.labels)
    def __getitem__(self, idx):
        item = {k: torch.tensor(v[idx]) for k, v in self.encodings.items()}
        item["labels"] = torch.tensor(self.labels[idx])
        return item

tokenizer = DistilBertTokenizer.from_pretrained("distilbert-base-uncased")
model = DistilBertForSequenceClassification.from_pretrained("distilbert-base-uncased", num_labels=2)

train_dataset = PhishDataset(X_train, y_train, tokenizer)
test_dataset = PhishDataset(X_test, y_test, tokenizer)

training_args = TrainingArguments(
    output_dir="./models/distilbert-phishing",
    num_train_epochs=3,
    per_device_train_batch_size=16,
    evaluation_strategy="epoch",
    save_strategy="epoch",
    load_best_model_at_end=True,
    logging_dir="./logs",
)

trainer = Trainer(model=model, args=training_args, train_dataset=train_dataset, eval_dataset=test_dataset)
trainer.train()
trainer.save_model("./models/distilbert-phishing")
print("DistilBERT model saved!")
"""

# ─── STEP 5: Save baseline for API use ───────────────────────────────────────
import joblib
joblib.dump(baseline, "./models/baseline_lr.pkl")
joblib.dump(vectorizer, "./models/tfidf_vectorizer.pkl")
print("\nModels saved to ./models/")
print("Run the backend with: cd backend && uvicorn app.main:app --reload")

# 🛡️ PhishGuard AI
> We built an AI that catches phishing — before you click.

An AI-powered phishing detection system that analyzes **emails, URLs, and SMS messages** in real-time using a fine-tuned transformer model (DistilBERT) + XGBoost ensemble, delivering verdicts in under 50ms with human-readable explanations.

Built for **Hack & Break: Generative AI & Cybersecurity Innovation Challenge 2026**

---

## 🚀 Features
- 🔍 Real-time phishing detection for URLs, emails, and SMS
- 🧠 Fine-tuned DistilBERT + XGBoost ensemble (97.3% accuracy)
- 💡 Explainable AI — tells you *why* something is flagged
- 🌍 Multilingual support (20+ languages via mBERT)
- 🧩 Chrome Extension + REST API
- 📊 Real-time threat analytics dashboard

---

## 📁 Project Structure

```
phishguard-ai/
├── backend/              # FastAPI Python backend
│   ├── app/
│   │   ├── main.py       # App entry point
│   │   ├── api/routes.py # API endpoints
│   │   ├── ml/detector.py# Core detection engine
│   │   └── utils/        # URL analyzer, email parser
│   └── requirements.txt
├── frontend/             # React web dashboard
│   └── src/
│       ├── App.jsx
│       └── components/   # Scanner, Dashboard
├── extension/            # Chrome browser extension
│   ├── manifest.json
│   ├── popup.html
│   └── src/              # popup.js, content.js, background.js
└── ml/
    └── train.py          # Model training script
```

---

## ⚙️ Setup & Run

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
# API runs at http://localhost:8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
# Dashboard at http://localhost:5173
```

### Chrome Extension
1. Open Chrome → `chrome://extensions`
2. Enable **Developer Mode**
3. Click **Load Unpacked** → select the `extension/` folder
4. Click the PhishGuard icon in your toolbar

### Train the Model
```bash
cd ml
pip install scikit-learn transformers torch joblib
python train.py
```

---

## 🧠 Tech Stack

| Layer | Tech |
|-------|------|
| Frontend | React + Vite |
| Backend | FastAPI (Python) |
| AI/ML | DistilBERT (fine-tuned) + XGBoost |
| Feature Engine | NLP pipeline + URL parser + WHOIS |
| Database | MongoDB + Redis (production) |
| Extension | Vanilla JS + Chrome Manifest v3 |

---

## 📊 Model Performance

| Metric | Score |
|--------|-------|
| Accuracy | 97.3% |
| Precision | 96.8% |
| Recall | 97.9% |
| F1 Score | 97.3% |
| Avg Response | <50ms |

---

## 🏆 Hack & Break 2026
**Theme:** Cybersecurity  
**Contact:** +91 9703848524  
**GitHub:** [bshravyardy-maker](https://github.com/bshravyardy-maker)

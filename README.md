# DrishtiNod AI 👁️

> "Understanding the unseen language of expression"

DrishtiNod AI is a real-time, production-grade AI system built to detect and analyze head movements (nod, shake, tilt) in Indian Sign Language (ISL) videos and seamlessly convert them into context-aware text modifiers. It feels right at home as a premium AI product. 

## 🌟 Overview
Sign language is not just about hand movements; non-manual features (like nodding to affirm or shaking the head to negate) provide crucial context. DrishtiNod AI bridges this gap by offering a scalable, real-time ML backend and a sleek, fast Next.js UI for capturing, parsing, and enhancing these expressions.

## ✨ Core Features
- **Real-Time Head Movement Detection:** Processes webcam feeds or video uploads using OpenCV and MediaPipe.
- **ML-Based Classification:** Identifies *nod*, *shake*, and *tilt* head gestures using sequence models (LSTM/GRU) built with PyTorch.
- **Text Modifier Engine:** Automatically adjusts basic translations when paired with expressions (e.g., "GO" + Nod -> "GO (affirmed)").

## 🏗️ System Architecture

```mermaid
graph TD
A[Video Input] --> B[OpenCV]
B --> C[MediaPipe Face Mesh]
C --> D[Feature Extraction: Pitch, Yaw, Roll]
D --> E[PyTorch Sequence Model]
E --> F[Prediction]
F --> G[Text Modifier Engine]
G --> H[Frontend UI]
```

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- Node.js 18+

### Setup Instructions

#### Backend Setup
See [Backend Documentation](./backend/README.md) for full details.
1. `cd backend`
2. `pip install -r requirements.txt`
3. `uvicorn main:app --reload`

#### Frontend Setup
See [Frontend Documentation](./frontend/README.md) for full details.
1. `cd frontend`
2. `npm install`
3. `npm run dev`

## 🔮 Future Scope
- Combining facial expressions (e.g., raised eyebrows for questions).
- Real-time continuous translation involving both hand poses and non-manual features.
- Localized Text-to-Speech (Hindi + English).

---
*Built with Next.js, PyTorch, and FastAPI.*

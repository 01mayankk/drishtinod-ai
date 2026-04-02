# DrishtiNod AI - Engine & Model Backend 🧠

The central nervous system of DrishtiNod. Built heavily around PyTorch and FastAPI, it tracks 468 facial landmarks to generate a streamlined sequence of parameters per frame (Pitch, Yaw, Roll) which drive our ML predictions.

## 🏗️ Backend Architecture Flow

```mermaid
graph LR
Client[Frontend Next.js] -->|video frames| API[FastAPI Endpoints]
API --> Extraction[MediaPipe & OpenCV]
Extraction --> Model[PyTorch LSTM]
Model --> Engine[Text Modifier]
Engine --> API
API -->|Modified Expressions| Client
```

## 🧠 Model Explanation & Feature Logic
Instead of processing full images, which has high latency, our model utilizes:
1. **MediaPipe Face Mesh:** To extract static structural coordinates of the user's face.
2. **Feature Extraction:** To compute Pitch, Yaw, and Roll based on perspective changes of face reference points across subsequent frames.
3. **Time-Series Classification:** A PyTorch-based LSTM model uses a rolling window of these extracted features to output probabilities for: `nod`, `shake`, `tilt`, and `neutral`.

## 📡 API Endpoints
- **`GET /health`**: General availability check.
- **`POST /predict`**: Ingress point for a series of frames or direct stream payload, returning the predicted movement and any applied modifiers to a given text.

## 🚀 Deployment Process (Hugging Face)
This service is configured for direct deployment to Hugging Face Spaces:
1. Define PyTorch model artifacts (`model.pth`).
2. Include a `Dockerfile` using a lightweight Python image.
3. Expose port 7860 as requested by the HF Spaces specifications.

## ⚙️ Running Locally
1. Ensure virtual environment:
   ```bash
   python -m venv venv
   source venv/Scripts/activate # Windows
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Boot the server:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

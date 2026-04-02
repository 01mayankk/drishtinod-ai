from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
import numpy as np
import base64
import cv2
from ml.feature_extraction import FaceFeatureExtractor
from ml.model import HeadMovementLSTM, get_prediction
from engine.text_modifier import modify_text

predict_router = APIRouter()

# Instantiate Dummy Models for Demonstration / Structure
model = HeadMovementLSTM()
extractor = FaceFeatureExtractor()

class PredictionRequest(BaseModel):
    base_text: str
    frames_base64: List[str] # List of base64 encoded JPG/PNG frames

@predict_router.post("/predict")
async def predict_movement(request: PredictionRequest):
    sequence = []
    
    for b64 in request.frames_base64:
        try:
            # Handle standard base64 data URIs
            img_data = base64.b64decode(b64.split(",")[1] if "," in b64 else b64)
            nparr = np.frombuffer(img_data, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            features = extractor.extract_features(img)
            if features:
                sequence.append(list(features))
        except Exception:
            pass # Skip invalid frames
            
    # Behavior if no faces detected or sequence is completely zeroed out
    if not sequence:
        movement = "neutral"
    else:
        movement = get_prediction(model, sequence)
        
    modified_text = modify_text(request.base_text, movement)
    
    return {
        "movement_detected": movement,
        "modified_text": modified_text,
        "base_text": request.base_text,
        "frames_processed": len(sequence)
    }

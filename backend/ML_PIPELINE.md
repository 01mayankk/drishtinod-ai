# DrishtiNod AI - Machine Learning Pipeline Documentation

This document explains how to orchestrate the dataset located in `backend/data`, prepare the ML features (Pitch, Yaw, Roll), train the LSTM model, and evaluate its accuracy.

## Directory Structure
The sequence of files to execute is located in `backend/scripts/`:
1. `prepare_data.py` (Feature Extraction & Dataset Generation)
2. `train.py` (PyTorch LSTM Training)
3. `evaluate.py` (Accuracy Assessment)

## Pre-requisites
Ensure you are in the `backend/` directory and your virtual environment with `torch`, `opencv-python`, `mediapipe`, and `scikit-learn` is active.

```bash
# Add scikit-learn to your environment for evaluation metrics calculation
pip install scikit-learn
```

---

## 🚀 Execution Sequence

### Step 1: Data Preparation
**Command:** `python scripts/prepare_data.py`
**What it does:** 
- Scans `data/ISL_CSLRT_Corpus/Frames_Word_Level` for image frames.
- Pushes every frame through the `feature_extraction.py` MediaPipe engine to produce numerical Pitch, Yaw, and Roll values.
- Determines the class label. Since the base dataset focuses on hands, the script applies a variance heuristic to automatically detect nods/shakes based on the mathematical variance of pitch/yaw across the frame sequence. 
- Saves the padded 30-frame sequence lists into `X.npy` and `y.npy` inside `backend/ml_data/`.

### Step 2: Model Training
**Command:** `python scripts/train.py`
**What it does:** 
- Loads `X.npy` (features) and `y.npy` (labels).
- Transmutes them to PyTorch tensors.
- Runs backpropagation on the `HeadMovementLSTM` model over multiple epochs using CrossEntropy Loss.
- Saves the optimal learned parameters out to `ml/model_weights.pth`.

### Step 3: Model Evaluation
**Command:** `python scripts/evaluate.py`
**What it does:** 
- Instantiates a clean model and loads the `model_weights.pth`.
- Passes the feature vectors to the model in `evaluation` mode.
- Prints overall accuracy (%) and a detailed classification breakdown for Neutral, Nod, Shake, and Tilt!

## Next Steps
Once the `model_weights.pth` file is generated, you can easily load it into the main backend prediction route (`components/predict.py`) using PyTorch's native methods:
```python
model = HeadMovementLSTM()
model.load_state_dict(torch.load("ml/model_weights.pth"))
```

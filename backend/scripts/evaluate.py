import os
import torch
import numpy as np
from torch.utils.data import DataLoader, TensorDataset
from sklearn.metrics import accuracy_score, classification_report
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from ml.model import HeadMovementLSTM

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'ml_data')
MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'ml', 'model_weights.pth')

def main():
    X_path = os.path.join(OUTPUT_DIR, 'X.npy')
    y_path = os.path.join(OUTPUT_DIR, 'y.npy')
    if not os.path.exists(X_path) or not os.path.exists(MODEL_PATH):
        print("Data or Model not found! Ensure prepare_data.py and train.py ran successfully.")
        return
        
    X_data = np.load(X_path)
    y_data = np.load(y_path)
    
    X_tensor = torch.tensor(X_data, dtype=torch.float32)
    y_tensor = torch.tensor(y_data, dtype=torch.long)
    
    dataset = TensorDataset(X_tensor, y_tensor)
    loader = DataLoader(dataset, batch_size=8, shuffle=False)
    
    model = HeadMovementLSTM()
    model.load_state_dict(torch.load(MODEL_PATH))
    model.eval()
    
    all_preds = []
    all_labels = []
    
    print("Evaluating model...")
    with torch.no_grad():
        for batch_X, batch_y in loader:
            outputs = model(batch_X)
            _, predicted = torch.max(outputs.data, 1)
            all_preds.extend(predicted.numpy())
            all_labels.extend(batch_y.numpy())
            
    acc = accuracy_score(all_labels, all_preds)
    print(f"Accuracy: {acc * 100:.2f}%")
    print("\nClassification Report:")
    target_names = ["neutral", "nod", "shake", "tilt"]
    print(classification_report(all_labels, all_preds, target_names=target_names, labels=[0, 1, 2, 3]))

if __name__ == "__main__":
    main()

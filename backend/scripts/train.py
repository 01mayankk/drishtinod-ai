import os
import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
from torch.utils.data import DataLoader, TensorDataset
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from ml.model import HeadMovementLSTM

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'ml_data')
MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'ml', 'model_weights.pth')

def main():
    X_path = os.path.join(OUTPUT_DIR, 'X.npy')
    y_path = os.path.join(OUTPUT_DIR, 'y.npy')
    if not os.path.exists(X_path) or not os.path.exists(y_path):
        print("Dataset not found! Run prepare_data.py first.")
        return
        
    X_data = np.load(X_path)
    y_data = np.load(y_path)
    
    X_tensor = torch.tensor(X_data, dtype=torch.float32)
    y_tensor = torch.tensor(y_data, dtype=torch.long)
    
    dataset = TensorDataset(X_tensor, y_tensor)
    loader = DataLoader(dataset, batch_size=8, shuffle=True)
    
    model = HeadMovementLSTM(input_size=3, hidden_size=64, num_layers=2, num_classes=4)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    
    epochs = 20
    print("Starting training...")
    for epoch in range(epochs):
        model.train()
        total_loss = 0
        for batch_X, batch_y in loader:
            optimizer.zero_grad()
            outputs = model(batch_X)
            loss = criterion(outputs, batch_y)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()
            
        print(f"Epoch [{epoch+1}/{epochs}], Loss: {total_loss/len(loader):.4f}")
        
    torch.save(model.state_dict(), MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")

if __name__ == "__main__":
    main()

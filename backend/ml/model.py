import torch
import torch.nn as nn
import torch.nn.functional as F

class HeadMovementLSTM(nn.Module):
    def __init__(self, input_size=3, hidden_size=64, num_layers=2, num_classes=4):
        super(HeadMovementLSTM, self).__init__()
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        
        # LSTM layer
        self.lstm = nn.LSTM(input_size, hidden_size, num_layers, batch_first=True, dropout=0.2)
        # Fully connected layer
        self.fc = nn.Linear(hidden_size, num_classes)
        
    def forward(self, x):
        h0 = torch.zeros(self.num_layers, x.size(0), self.hidden_size).to(x.device) 
        c0 = torch.zeros(self.num_layers, x.size(0), self.hidden_size).to(x.device)
        
        out, _ = self.lstm(x, (h0, c0))  
        out = self.fc(out[:, -1, :])
        return out

def get_prediction(model: HeadMovementLSTM, sequence: list):
    """
    Given a list of (pitch, yaw, roll) tuples, runs inference.
    Classes: 0=neutral, 1=nod, 2=shake, 3=tilt
    """
    if len(sequence) == 0:
        return "neutral"
        
    seq_tensor = torch.tensor([sequence], dtype=torch.float32)
    model.eval()
    with torch.no_grad():
        outputs = model(seq_tensor)
        _, predicted = torch.max(outputs.data, 1)
        
    classes = ["neutral", "nod", "shake", "tilt"]
    return classes[predicted.item()]

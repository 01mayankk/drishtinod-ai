import os
import glob
import cv2
import numpy as np
import sys

# Ensure backend root is in path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from ml.feature_extraction import FaceFeatureExtractor

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'ISL_CSLRT_Corpus', 'Frames_Word_Level')
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'ml_data')

def create_synthetic_labels(sequence):
    """
    Since the ISL dataset focuses on hand signs, we use a heuristic 
    variance on yaw/pitch/roll to simulate 'nod' (1), 'shake' (2), 'tilt' (3), 'neutral' (0).
    """
    seq_arr = np.array(sequence)
    if len(seq_arr) < 5:
         return 0
    pitch_var = np.var(seq_arr[:, 0])
    yaw_var = np.var(seq_arr[:, 1])
    roll_var = np.var(seq_arr[:, 2])
    
    if pitch_var > yaw_var and pitch_var > roll_var and pitch_var > 10:
        return 1 # nod
    elif yaw_var > pitch_var and yaw_var > roll_var and yaw_var > 10:
        return 2 # shake
    elif roll_var > pitch_var and roll_var > yaw_var and roll_var > 10:
        return 3 # tilt
    return 0 # neutral

def main():
    print("Initializing Feature Extractor...")
    extractor = FaceFeatureExtractor()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    X = []
    y = []
    
    # Process up to 50 folders of frames for demonstration
    folders = glob.glob(os.path.join(DATA_DIR, "*"))[:50]
    if not folders:
         print("No subfolders found. Place frame folders in data/ISL_CSLRT_Corpus/Frames_Word_Level/")
         return
         
    print(f"Found {len(folders)} folders to process...")
    
    for folder in folders:
        frames = sorted(glob.glob(os.path.join(folder, "*.jpg"))) + sorted(glob.glob(os.path.join(folder, "*.png")))
        sequence = []
        for frame_path in frames:
            img = cv2.imread(frame_path)
            if img is not None:
                features = extractor.extract_features(img)
                if features:
                    sequence.append(list(features))
        
        # Pad or truncate sequence to length 30
        if len(sequence) > 0:
            seq_arr = np.array(sequence)
            label = create_synthetic_labels(seq_arr)
            
            # Normalize length to 30 frames
            if len(seq_arr) > 30:
                seq_arr = seq_arr[:30]
            elif len(seq_arr) < 30:
                pad = np.zeros((30 - len(seq_arr), 3))
                seq_arr = np.vstack([seq_arr, pad])
                
            X.append(seq_arr)
            y.append(label)
    
    X = np.array(X)
    y = np.array(y)
    
    if len(X) == 0:
         print("No valid faces found in dataset.")
         return
         
    np.save(os.path.join(OUTPUT_DIR, 'X.npy'), X)
    np.save(os.path.join(OUTPUT_DIR, 'y.npy'), y)
    print(f"Data preparation complete! Saved array X shape: {X.shape}, y shape: {y.shape}")

if __name__ == "__main__":
    main()

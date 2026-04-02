import cv2
import math
import mediapipe as mp
import numpy as np

FACE_3D_MODEL_POINTS = np.array([
    (0.0, 0.0, 0.0),             # Nose tip
    (0.0, -330.0, -65.0),        # Chin
    (-225.0, 170.0, -135.0),     # Left eye left corner
    (225.0, 170.0, -135.0),      # Right eye right corner
    (-150.0, -150.0, -125.0),    # Left mouth corner
    (150.0, -150.0, -125.0)      # Right mouth corner
], dtype=np.float64)

LANDMARK_INDICES = [1, 152, 33, 263, 61, 291]

class FaceFeatureExtractor:
    def __init__(self):
        import os
        model_path = os.path.join(os.path.dirname(__file__), 'face_landmarker.task')
        BaseOptions = mp.tasks.BaseOptions
        FaceLandmarker = mp.tasks.vision.FaceLandmarker
        FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions
        VisionRunningMode = mp.tasks.vision.RunningMode

        options = FaceLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=model_path),
            running_mode=VisionRunningMode.IMAGE,
            num_faces=1)
        self.detector = FaceLandmarker.create_from_options(options)
        
    def extract_features(self, image: np.ndarray):
        """
        Extracts Pitch, Yaw, Roll from an image frame using solvePnP.
        Returns: tuple (pitch, yaw, roll) or None if no face detected.
        """
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=image_rgb)
        detection_result = self.detector.detect(mp_image)
        
        if not detection_result.face_landmarks:
            return None
            
        face_landmarks = detection_result.face_landmarks[0]
        h, w, c = image.shape
        
        image_points = np.zeros((6, 2), dtype=np.float64)
        for i, idx in enumerate(LANDMARK_INDICES):
            landmark = face_landmarks[idx]
            image_points[i] = [landmark.x * w, landmark.y * h]
            
        focal_length = w
        camera_matrix = np.array([
            [focal_length, 0, w / 2],
            [0, focal_length, h / 2],
            [0, 0, 1]
        ], dtype=np.float64)
        
        dist_coeffs = np.zeros((4, 1), dtype=np.float64)
        
        success, rotation_vector, translation_vector = cv2.solvePnP(
            FACE_3D_MODEL_POINTS, image_points, camera_matrix, dist_coeffs, flags=cv2.SOLVEPNP_ITERATIVE
        )
        
        if not success:
            return None
            
        rotation_matrix, _ = cv2.Rodrigues(rotation_vector)
        proj_matrix = np.hstack((rotation_matrix, translation_vector))
        euler_angles = cv2.decomposeProjectionMatrix(proj_matrix)[6]
        
        pitch, yaw, roll = [float(angle[0]) for angle in euler_angles]
        return pitch, yaw, roll

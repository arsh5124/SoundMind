from deepface import DeepFace
import cv2

def detect_emotion(image_path):

    result = DeepFace.analyze(
        img_path=image_path,
        actions=['emotion'],
        enforce_detection=False
    )

    emotion = result[0]['dominant_emotion']

    return emotion
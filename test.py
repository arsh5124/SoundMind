from model.emotion_detector import detect_emotion

emotion = detect_emotion("test.jpg")

print("Detected Emotion:", emotion)
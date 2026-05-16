# SoundMind 🎵🧠

An Emotion-Aware Music Recommendation System that detects human emotions using AI/ML techniques and recommends songs based on the detected mood.

## 📌 Project Overview

SoundMind analyzes facial expressions in real-time using computer vision and machine learning models to identify emotions such as:

- Happy
- Sad
- Angry
- Neutral
- Fear
- Surprise

Based on the detected emotion, the system recommends suitable songs to improve user experience and mood engagement.


## 🚀 Features

- Real-time emotion detection using webcam
- AI/ML-based facial emotion recognition
- Emotion-based music recommendation
- User-friendly interface
- Music recommendation history storage
- SQLite database integration
- Fast and lightweight system


## 🛠️ Technologies Used

### Programming Language
- Python

### Libraries & Frameworks
- OpenCV
- TensorFlow / Keras
- NumPy
- Pandas
- Tkinter / Streamlit / Flask
- SQLite3

### Concepts Used
- Machine Learning
- Deep Learning
- Computer Vision
- Emotion Recognition
- Recommendation Systems


## 📂 Project Structure

```bash
SoundMind/
│── dataset/
│── models/
│── music/
│── database/
│── static/
│── templates/
│── main.py
│── emotion_detector.py
│── recommender.py
│── database.py
│── requirements.txt
│── README.md
```


## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/arsh5124/SoundMind.git
```

Move into the project folder:

```bash
cd SoundMind
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```


## 💾 Database

SQLite database is used to store:

- Detected emotions
- Recommended songs
- User activity history
- Timestamps

Example table:

```sql
CREATE TABLE history (
    id INTEGER PRIMARY KEY,
    emotion TEXT,
    song TEXT
);
```


## 🎯 Future Improvements

- Spotify API integration
- Personalized recommendations
- Voice emotion detection
- Mobile application support
- Better deep learning models

## 👥 Contributors

- Mohammad Arsh
- Shristy Sharma


## 📜 License

This project is developed for educational and learning purposes.

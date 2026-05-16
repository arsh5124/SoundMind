from flask import Flask, render_template, request, jsonify
from database.db import create_table, save_history
from model.emotion_detector import detect_emotion
from recommender.music_recommender import recommend_music

import base64

app = Flask(__name__)
create_table()

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/detect", methods=["POST"])
def detect():

    data = request.json["image"]

    image_data = data.split(",")[1]

    with open("captured.jpg", "wb") as f:
        f.write(base64.b64decode(image_data))

    emotion = detect_emotion("captured.jpg")

    songs = recommend_music(emotion)
    for song in songs:
        save_history(
             emotion,
             song['name']
        )
    

    return jsonify({
        "emotion": emotion,
        "songs": songs
    })


if __name__ == "__main__":
    app.run(debug=True)
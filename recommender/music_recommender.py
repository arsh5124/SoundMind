import os
import spotipy

from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyClientCredentials

load_dotenv()

client_id = os.getenv("SPOTIFY_CLIENT_ID")
client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")

sp = spotipy.Spotify(
    auth_manager=SpotifyClientCredentials(
        client_id=client_id,
        client_secret=client_secret
    )
)


def recommend_music(emotion):

    try:

        query = f"{emotion} songs"

        results = sp.search(
            q=query,
            limit=10,
            type="track"
        )

        songs = []

        for item in results['tracks']['items']:

            song = {

                "name": item['name'],

                "artist": item['artists'][0]['name'],

                "url": item['external_urls']['spotify'],

                "preview": item.get('preview_url'),

                "image":
                    item['album']['images'][0]['url']
                    if item['album']['images']
                    else ""

            }

            songs.append(song)

        return songs

    except Exception as e:

        print("Spotify API Error:", e)

        fallback = [

            {
                "name": "Happy",
                "artist": "Pharrell Williams",
                "url": "https://open.spotify.com/",
                "preview": None,
                "image": "https://i.scdn.co/image/ab67616d0000b273b5f4d2fca6406e2d8d1f7d6d"
            },

            {
                "name": "Believer",
                "artist": "Imagine Dragons",
                "url": "https://open.spotify.com/",
                "preview": None,
                "image": "https://i.scdn.co/image/ab67616d0000b273e5e8dbd3b6d292743ffb391d"
            }

        ]

        return fallback
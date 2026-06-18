import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("LASTFM_API_KEY")

BASE_URL = "https://ws.audioscrobbler.com/2.0/"


DEFAULT_COVER = (
    "https://lastfm.freetls.fastly.net/i/u/300x300/"
    "2a96cbd8b46e442fc41c2b86b821562f.png"
)


def search_song(song):

    params = {
        "method": "track.search",
        "track": song,
        "api_key": API_KEY,
        "format": "json",
        "limit": 10
    }

    response = requests.get(BASE_URL, params=params)

    data = response.json()

    tracks = data.get("results", {}) \
                 .get("trackmatches", {}) \
                 .get("track", [])

    if isinstance(tracks, dict):
        tracks = [tracks]

    for track in tracks:

        if "image" not in track:
            track["image"] = [
                {"#text": DEFAULT_COVER}
            ]

    return tracks[:10]


def get_similar_tracks(track, artist):

    params = {
        "method": "track.getsimilar",
        "track": track,
        "artist": artist,
        "api_key": API_KEY,
        "format": "json",
        "limit": 10
    }

    response = requests.get(BASE_URL, params=params)

    data = response.json()

    tracks = data.get(
        "similartracks",
        {}
    ).get(
        "track",
        []
    )

    for t in tracks:

        if "image" not in t:
            t["image"] = [
                {"#text": DEFAULT_COVER}
            ]

    return tracks[:10]
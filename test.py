from lastfm.api import get_similar_tracks

tracks = get_similar_tracks(
    "Believer",
    "Imagine Dragons"
)

print(tracks[0])
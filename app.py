from flask import Flask, render_template, request, redirect
import sqlite3

from lastfm.api import search_song, get_similar_tracks

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect("music.db")
    conn.row_factory = sqlite3.Row
    return conn


def save_search(song_name, artist):
    conn = get_db()
    conn.execute(
        "INSERT INTO search_history(song_name, artist) VALUES (?, ?)",
        (song_name, artist)
    )
    conn.commit()
    conn.close()


@app.route("/", methods=["GET", "POST"])
def home():

    song = None
    recommendations = []

    if request.method == "POST":

        query = request.form["song"]

        results = search_song(query)

        if results:

            song = results[0]

            save_search(
                song["name"],
                song["artist"]
            )

            recommendations = get_similar_tracks(
                song["name"],
                song["artist"]
            )

    return render_template(
        "index.html",
        song=song,
        recommendations=recommendations
    )


@app.route("/favorite", methods=["POST"])
def favorite():

    song = request.form["song"]
    artist = request.form["artist"]

    conn = get_db()

    conn.execute(
        """
        INSERT INTO favorites(song_name, artist)
        VALUES (?,?)
        """,
        (song, artist)
    )

    conn.commit()
    conn.close()

    return redirect("/favorites")


@app.route("/favorites")
def favorites():

    conn = get_db()

    songs = conn.execute(
        """
        SELECT *
        FROM favorites
        ORDER BY id DESC
        """
    ).fetchall()

    conn.close()

    return render_template(
        "favorites.html",
        songs=songs
    )


@app.route("/playlists")
def playlists():

    conn = get_db()

    songs = conn.execute(
        """
        SELECT *
        FROM search_history
        ORDER BY id DESC
        """
    ).fetchall()

    conn.close()

    return render_template(
        "playlists.html",
        songs=songs
    )


if __name__ == "__main__":
    app.run(debug=True)
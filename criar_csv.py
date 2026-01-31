import pandas as pd
import os

os.makedirs("data", exist_ok=True)

data = {
    "month": [1, 1, 1],
    "year": [2020, 2020, 2020],
    "rank": [1, 2, 3],
    "title": ["Blinding Lights", "Circles", "The Box"],
    "artist": ["The Weeknd", "Post Malone", "Roddy Ricch"],
    "spotify_url": [
        "https://open.spotify.com/track/0VjIjW4GlUZAMYd2vXMi3b",
        "https://open.spotify.com/track/21jGcNKet2qwijlDFuPiPb",
        "https://open.spotify.com/track/0nbXyq5TXYPCO7pr3N8S4I"
    ]
}

df = pd.DataFrame(data)
df.to_csv("data/top_songs.csv", index=False)

print("CSV criado com sucesso!")

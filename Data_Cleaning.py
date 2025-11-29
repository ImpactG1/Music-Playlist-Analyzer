import pandas as pd
import numpy as np

df = pd.read_csv("raw_playlist.csv")

# Strip spaces
for col in df.select_dtypes(include=['object']).columns:
    df[col] = df[col].map(lambda x: x.strip() if isinstance(x, str) else x)

# Proper case
df['song_name'] = df['song_name'].str.title()
df['artist'] = df['artist'].str.title()
df['genre'] = df['genre'].str.lower()

# Standardize artists manually
artist_map = {
    "The Weknd": "The Weeknd",
    "The Weeknd": "The Weeknd",
    "The Weeknd ": "The Weeknd",
    "Post Malone": "Post Malone",
    "Alan Walker": "Alan Walker",
    "Chain Smokers": "Chainsmokers",
    "Chainsmokers": "Chainsmokers",
    "J. Balvn": "J Balvin",
    "J Balvin": "J Balvin",
    "Linkin  Park": "Linkin Park",
    "Linkin Park": "Linkin Park",
    "Imagein Dragons": "Imagine Dragons",
    "Imagine Dragons": "Imagine Dragons",
    "Remma": "Rema",
    "Rema": "Rema"
}

df['artist'] = df['artist'].replace(artist_map)

# Genre mapping
genre_map = {
    "pop": "pop",
    "p0p": "pop",
    "hiphop": "hip-hop",
    "hip hop": "hip-hop",
    "rock": "rock",
    "r0ck": "rock",
    "edm": "edm",
    "alt": "alternative",
    "alternative": "alternative",
    "latin": "latin",
    "latn": "latin",
    "afrobeat": "afrobeat",
    "afr0beat": "afrobeat"
}
df['genre'] = df['genre'].replace(genre_map)

# Convert numbers
df['release_year'] = pd.to_numeric(df['release_year'], errors='coerce')
df['duration_sec'] = pd.to_numeric(df['duration_sec'], errors='coerce')

# Fix invalid numbers
df.loc[(df['release_year'] < 1900) | (df['release_year'] > 2025), 'release_year'] = np.nan
df.loc[(df['duration_sec'] < 60) | (df['duration_sec'] > 500), 'duration_sec'] = np.nan

# Fill missing
df['duration_sec'] = df['duration_sec'].fillna(df['duration_sec'].mean())
df['release_year'] = df['release_year'].fillna(df['release_year'].median())

# 🔥 Remove duplicates NOW
df = df.drop_duplicates(subset=['song_name', 'artist'], keep='first')

df.to_csv("clean_playlist.csv", index=False)

print(df)

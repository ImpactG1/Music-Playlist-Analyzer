import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned CSV
df = pd.read_csv("clean_playlist.csv")

# --- 1. Bar Chart: Duration per Song ---
plt.figure(figsize=(12,6))
plt.bar(df['song_name'], df['duration_sec'])
plt.xticks(rotation=45, ha='right')
plt.title("Duration per Song")
plt.xlabel("Song")
plt.ylabel("Duration (seconds)")
plt.tight_layout()
plt.show()

# --- 2. Bar Chart: Genre Distribution ---
genre_counts = df['genre'].value_counts()

plt.figure(figsize=(8,5))
plt.bar(genre_counts.index, genre_counts.values)
plt.title("Genre Distribution (Bar Chart)")
plt.xlabel("Genre")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# --- 3. Pie Chart: Genre Distribution ---
plt.figure(figsize=(7,7))
plt.pie(genre_counts.values, labels=genre_counts.index, autopct="%1.1f%%")
plt.title("Genre Distribution (Pie Chart)")
plt.show()

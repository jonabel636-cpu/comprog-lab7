import pandas as pd

df = pd.read_csv("spotify_top_1000_tracks.csv")

print(df.head())
print(df.columns)

df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
df['year'] = df['release_date'].dt.year

df['track_name'] = df['track_name'].str.strip()
df['artist'] = df['artist'].str.strip()

df = df.drop_duplicates(subset=['track_name', 'artist'])

print("✅ Data cleaned successfully")


import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns

student_name = "Jonabel Jocson"
student_id = "251268"

id_num = int(student_id[-3:])
student_name = "Jonabel Jocson"
student_id = "251268"
color1 = f"#{(id_num * 7) % 256:02x}{(id_num * 3) % 256:02x}{(id_num * 5) % 256:02x}"
color2 = f"#{(id_num * 2) % 256:02x}{(id_num * 9) % 256:02x}{(id_num * 4) % 256:02x}"

# ======================================================
# DECADE ANALYSIS - TOP ARTISTS
# ======================================================

# Colors
color1 = "#5dc88f"
color2 = "#C56D6D"

# Ensure datetime + year + decade
df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
df['year'] = df['release_date'].dt.year
df['decade'] = (df['year'] // 10) * 10

# Clean missing values
df = df.dropna(subset=['decade', 'artist', 'popularity'])

# Define top 3 artists
top3 = df['artist'].value_counts().head(3).index

# Group data
avg_artist_decade = (
    df.groupby(['decade', 'artist'])['popularity']
    .mean()
    .unstack()
    .fillna(0)
)

# Keep only top 3 artists safely
avg_artist_decade = avg_artist_decade[top3]

# Plot
plt.figure(figsize=(8, 4))

avg_artist_decade.plot(kind='bar', color=[color1, color2, "#4C78A8"])

plt.title(f"{student_name} ({student_id})\nAverage Popularity by Decade (Top 3 Artists)")
plt.ylabel('Average Popularity')
plt.xlabel('Decade')

plt.tight_layout()

plt.savefig("outputs/avg_popularity_by_decade.png")

plt.close()

print("✅ Decade popularity plot saved")
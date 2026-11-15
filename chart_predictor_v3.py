# ====================================================================
# GLOBAL CHART PREDICTOR: GENRE & STREAMING DATAFRAME (v3.0)
# Objective: Use Pandas DataFrames to analyze original West African chart data
# ====================================================================

import pandas as pd

print("🎵 BUILDING ORIGINAL CHART DATAFRAME...\n")

# 1. ORIGINAL DATASET: Curated real-world track metrics
chart_data = [
    {"track": "Ku Lo Sa",     "artist": "Oxlade",   "genre": "Afrobeats", "bpm": 100, "streams": 620000},
    {"track": "Pray",         "artist": "Wizkid",   "genre": "Afrobeats", "bpm": 102, "streams": 480000},
    {"track": "Unavailable",  "artist": "Davido",   "genre": "Afrobeats", "bpm": 118, "streams": 890000},
    {"track": "Wait For U",   "artist": "Future",   "genre": "Hip-Hop",   "bpm": 83,  "streams": 750000},
    {"track": "Sprinter",     "artist": "Central Cee", "genre": "UK Rap", "bpm": 141, "streams": 920000}
]

# Convert our original data into a structured Pandas DataFrame
df_charts = pd.DataFrame(chart_data)

# 2. FEATURE ENGINEERING: Create a new column automatically
# Calculating streams per BPM (Tempo Efficiency)
df_charts['tempo_efficiency'] = round(df_charts['streams'] / df_charts['bpm'], 2)

print("📊 FULL STRUCTURED CHART TABLE:\n")
print(df_charts)
print("\n" + "=" * 75 + "\n")

# 3. ANALYTICAL INSIGHT: Group by Genre to find average streaming volume
print("📈 AVERAGE WEEKLY STREAMS BY GENRE:\n")
genre_averages = df_charts.groupby('genre')['streams'].mean()

for genre, avg_streams in genre_averages.items():
    print(f"   ▪️ {genre}: {avg_streams:,.0f} average weekly streams")

import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

# Load data from SQLite
database = Path(__file__).resolve().parents[1] / "data/youtube_etl.db"
if not database.exists():
    st.info("Run python main_etl_pipeline.py --demo from the project folder first, or run the live ETL with a privately configured key.")
    st.stop()
conn = sqlite3.connect(database)
df = pd.read_sql_query("SELECT * FROM youtube_videos", conn)
conn.close()

st.title("📊 YouTube Channel Video Dashboard")
if "channel_title" in df and df["channel_title"].eq("SYNTHETIC DEMO").all():
    st.warning("Synthetic demo data. This run does not call the YouTube API.")
st.write(f"Total Videos: {len(df)}")
st.dataframe(df)

# Publish by day of week
st.subheader("Video Publishing Days")
st.bar_chart(df["published_day_of_week"].value_counts())

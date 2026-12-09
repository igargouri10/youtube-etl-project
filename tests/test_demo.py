from pathlib import Path
import subprocess
import sys
import sqlite3

def test_demo_pipeline_runs_from_another_directory(tmp_path):
    root=Path(__file__).resolve().parents[1]
    subprocess.run([sys.executable,str(root/'main_etl_pipeline.py'),'--demo'],cwd=tmp_path,check=True)
    with sqlite3.connect(root/'data/youtube_etl.db') as con:
        rows=con.execute('select title, published_day_of_week, channel_title from youtube_videos').fetchall()
    assert len(rows)==3
    assert all(r[2]=='SYNTHETIC DEMO' for r in rows)
    assert all('\n' not in r[0] and r[0]==r[0].strip() for r in rows)
    assert {r[1] for r in rows}=={'Monday','Wednesday','Friday'}

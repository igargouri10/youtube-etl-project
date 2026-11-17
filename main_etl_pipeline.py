"""Run the ETL stages in order; use --demo for synthetic data without credentials."""
from pathlib import Path
import argparse
import os
import subprocess
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--demo', action='store_true', help='Use synthetic records without API access.')
    args = parser.parse_args()
    if args.demo:
        (ROOT / 'data/raw').mkdir(parents=True, exist_ok=True)
        pd.DataFrame([
            {'video_id':'demo_001','title':'  Synthetic: SQL joins\nexplained  ','published_at':'2026-01-05T12:00:00Z','channel_title':'SYNTHETIC DEMO'},
            {'video_id':'demo_002','title':'Synthetic: data validation','published_at':'2026-01-07T12:00:00Z','channel_title':'SYNTHETIC DEMO'},
            {'video_id':'demo_003','title':'Synthetic: batch traceability','published_at':'2026-01-09T12:00:00Z','channel_title':'SYNTHETIC DEMO'},
        ]).to_csv(ROOT / 'data/raw/youtube_videos.csv',index=False)
        print('SYNTHETIC DEMO: live API extraction skipped.',flush=True)
    else:
        if not os.environ.get('YOUTUBE_API_KEY','').strip():
            parser.error('Set YOUTUBE_API_KEY privately, or use --demo.')
        subprocess.run([sys.executable,'extract/fetch_youtube_data.py'],cwd=ROOT,check=True)
    for stage in ['transform/transform_youtube_data.py','load/load_to_sqlite.py']:
        subprocess.run([sys.executable,stage],cwd=ROOT,check=True)
    print('ETL completed: data/youtube_etl.db',flush=True)

if __name__ == '__main__':
    main()

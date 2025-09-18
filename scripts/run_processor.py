import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import argparse
import json
from processor.cleaner import clean_text
from processor.deduper import Deduper
from storage.writer import write_parquet

def process(infile, outpath):
    ded = Deduper()
    rows = []
    with open(infile, 'r', encoding='utf-8') as f:
        for line in f:
            obj = json.loads(line)
            tid = obj.get('id') or obj.get('tweet_id')
            if not tid:
                continue
            if ded.seen(str(tid)):
                continue
            text = obj.get('text', '') or obj.get('full_text', '')
            cleaned = clean_text(text)
            pm = obj.get('public_metrics', {})
            rows.append({
                'tweet_id': str(tid),
                'username': obj.get('author_id') or obj.get('username'),
                'timestamp_utc': obj.get('created_at'),
                'text_raw': text,
                'text_clean': cleaned,
                'hashtags': [h.get('tag') for h in (obj.get('entities', {}).get('hashtags', []) or [])],
                'mentions': [m.get('username') for m in (obj.get('entities', {}).get('mentions', []) or [])],
                'retweets': pm.get('retweet_count', 0),
                'likes': pm.get('like_count', 0),
                'replies': pm.get('reply_count', 0),
            })
    write_parquet(rows, outpath)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--out-dir', required=True)
    args = parser.parse_args()
    process(args.input, args.out_dir + '/tweets.parquet')

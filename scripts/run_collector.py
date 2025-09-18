import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import asyncio
import argparse
import yaml
import json

from collector.x_api_collector import XApiCollector

async def run(args):
    cfg = yaml.safe_load(open(args.config))
    token = cfg.get('x_api', {}).get('bearer_token') or ''
    query = ' OR '.join([h.strip() for h in args.hashtags.split(',')])
    collector = XApiCollector(token, query, max_results=100)
    out = open(args.out, 'w', encoding='utf-8')
    count = 0
    try:
        async for tweet in collector.stream_tweets():
            out.write(json.dumps(tweet, ensure_ascii=False) + '\n')
            count += 1
            if args.max and count >= args.max:
                break
    finally:
        out.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', required=True)
    parser.add_argument('--hashtags', required=True)
    parser.add_argument('--out', required=True)
    parser.add_argument('--max', type=int, default=None)
    args = parser.parse_args()
    asyncio.run(run(args))

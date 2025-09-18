import os
import aiohttp
import asyncio
import json
from typing import AsyncIterator

SEARCH_URL = "https://api.twitter.com/2/tweets/search/recent"

class XApiCollector:
    def __init__(self, bearer_token: str, query: str, max_results: int = 100):
        self.bearer = bearer_token
        self.query = query
        self.max_results = max_results

    async def _page(self, session, params):
        async with session.get(SEARCH_URL, params=params, timeout=30) as resp:
            if resp.status == 429:
                raise RuntimeError("Rate limited: HTTP 429")
            resp.raise_for_status()
            return await resp.json()

    async def stream_tweets(self) -> AsyncIterator[dict]:
        headers = {"Authorization": f"Bearer {self.bearer}"}
        params = {
            "query": self.query,
            "tweet.fields": "created_at,public_metrics,entities,lang,author_id",
            "max_results": str(self.max_results),
        }
        async with aiohttp.ClientSession(headers=headers) as session:
            next_token = None
            while True:
                if next_token:
                    params['next_token'] = next_token
                page = await self._page(session, params)
                for tweet in page.get('data', []):
                    yield tweet
                meta = page.get('meta', {})
                next_token = meta.get('next_token')
                if not next_token:
                    break
                await asyncio.sleep(1)  # polite pause

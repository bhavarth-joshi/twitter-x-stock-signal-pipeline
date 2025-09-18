import pyarrow as pa
import pyarrow.parquet as pq
from datetime import datetime

SCHEMA = pa.schema([
    pa.field('tweet_id', pa.string()),
    pa.field('username', pa.string()),
    pa.field('timestamp_utc', pa.timestamp('s')),
    pa.field('text_raw', pa.string()),
    pa.field('text_clean', pa.string()),
    pa.field('hashtags', pa.list_(pa.string())),
    pa.field('mentions', pa.list_(pa.string())),
    pa.field('retweets', pa.int64()),
    pa.field('likes', pa.int64()),
    pa.field('replies', pa.int64()),
])

def write_parquet(rows, out_path):
    if not rows:
        return
    
    for row in rows:
        if isinstance(row.get("timestamp_utc"), str):
            row["timestamp_utc"] = datetime.fromisoformat(
                row["timestamp_utc"].replace("Z", "+00:00")
            )

    table = pa.Table.from_pylist(rows, schema=SCHEMA)
    pq.write_table(table, out_path)

# Twitter/X Stock-Signal Pipeline — README

IMPORTANT: This implementation assumes you have legal access to X (Twitter) data via API or licensed dumps.
Do NOT use scraping methods that violate the platform's Terms of Service.

Quickstart:
1. Create venv and install: `pip install -r requirements.txt`
2. Configure `configs/example_config.yaml` with your bearer token (do NOT commit).
3. Run collector: `python scripts/run_collector.py --config configs/example_config.yaml --hashtags "#nifty50,#sensex,#intraday,#banknifty" --out raw.jsonl --max 2000`
4. Run processor: `python scripts/run_processor.py --input raw.jsonl --out-dir output`

# Wyckoff Options Spread Scanner

## What It Does
Checks a ticker for a simple volume spike near support or resistance and, if found, suggests a basic $5-wide credit spread idea with risk checks.

## Why It Exists
Turns a repetitive manual check ("is volume high and price near the low/high?") into a short, repeatable script.

## Approach
- Data ingestion: recent daily bars from Yahoo Finance chart API (plain requests)
- Market-structure detection: volume spike + close location in the recent range
- Signal construction: high volume near lows → bull put idea; near highs → bear call idea
- Spread validation: width, approximate credit, max loss, and multiplier
- Risk controls: reject if max loss is too high

## Installation
```bash
python -m venv .venv
source .venv/bin/activate   # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## Usage
```bash
PYTHONPATH=src python -m wyckoff_scanner.main NVDA
```

## Example Output
See `examples/sample_output.txt` (generated with the current config).

## Tests
```bash
pytest
```

## Limitations
- Very simplified volume + location check (not full classical Wyckoff phases).
- Volume spike threshold is set to 0.8× average so examples more often show a signal.
- Credit is a rough estimate (~1% of price), not live option prices.
- Fixed $5 width only.
- Educational/research only.

## Disclaimer
Educational and research software only. Not investment advice. Options trading involves substantial risk of loss.

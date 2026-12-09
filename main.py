"""ETH Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes a single sharp ETH call for the next trading day (Thu 10 Dec 2026)
to /output/entry.txt (falling back to ./output/entry.txt only when /output
is not writable, e.g. during local development).

Self-contained: no network reads, no secrets, no code read from elsewhere
at run time. The entry text is embedded below and validated before writing.

Research basis (9 Dec 2026, pre-opening prep):
- ETH ~$1,443 (Binance ETH/USDT); 8 Dec close $1,440.75, intraday low
  $1,407.00, high $1,467.20; down ~32% over the past month.
- Catalyst: U.S. Bureau of Labor Statistics publishes November CPI at
  8:30 a.m. ET on Thu 10 Dec 2026, one day after the FOMC decision
  (2 p.m. ET 9 Dec). A cool print revives Fed rate-cut bets — the sharpest
  checkable, price-moving catalyst for the day.
- Invalidation: $1,407.00, the 8 Dec intraday low, just below current
  levels; a trade below it genuinely voids the bullish call.
- Direction: up ("rises") — one direction only, no hedge, no range.
"""

import os
import re
import sys

ENTRY = (
    "ETH rises on Dec 10 as a cool November CPI print at 8:30 a.m. ET "
    "revives Fed rate-cut bets; wrong if ETH trades below $1,407.00."
)

BANNED_TOKENS = (
    "maybe", "could", "might", "possibly", "either way", "range",
    "between", "or falls", "or drops", "or declines", "or lower",
    "or higher", "if not", "unless", "hedge",
)
DIRECTION_WORDS = ("rises", "falls", "drops", "climbs", "declines")


def _sentence_count(text):
    """Count sentences, ignoring the dots in 'a.m.'/'p.m.' and decimals."""
    scrubbed = re.sub(r"\b[ap]\.m\.", "", text, flags=re.IGNORECASE)
    scrubbed = re.sub(r"\d\.\d+", "N", scrubbed)
    return len([s for s in scrubbed.split(".") if s.strip()])


def validate(text):
    """Self-validation: one direction, one exact invalidation price, 1-240 chars."""
    if not (1 <= len(text) <= 240):
        raise ValueError(f"entry length {len(text)} outside 1-240")
    if not text.strip():
        raise ValueError("entry is blank")
    lowered = text.lower()
    for token in BANNED_TOKENS:
        if token in lowered:
            raise ValueError(f"banned hedge/range token: {token!r}")
    hits = [w for w in DIRECTION_WORDS if re.search(rf"\b{w}\b", lowered)]
    if len(hits) != 1:
        raise ValueError(f"expected exactly one direction word, got {hits}")
    if text.count("$") != 1:
        raise ValueError(f"expected exactly one $ price, got {text.count('$')}")
    if not re.search(r"\$\d[\d,]*\.\d{2}", text):
        raise ValueError("invalidation price must be an exact $ amount")
    if _sentence_count(text) not in (1, 2):
        raise ValueError("entry must be 1-2 sentences")


def main():
    validate(ENTRY)
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "output", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""The Daily Solana Research Formula.

Writes one workflow formula (596 chars, UTF-8) to /output/entry.txt,
or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set. Standard library
only; deterministic output, no network, no environment secrets.
"""

import os

ENTRY = """SOL DAILY LOOP \u2014 07:00 UTC cron (n8n):
1 PULL CoinGecko SOL price/24h vol; Helius top-20 DEX pairs; Birdeye screener; Santiment social; Jupiter API.
2 SCORE: flag if SOL \u00b15%/1h, DEX vol >2x 7d median, new-pair liq >$50k & <10 holders, or Santiment spike >3\u03c3.
3 VERIFY: needs 2 sources; drop if 1 only or Helius lag >5min.
4 ALERT: Telegram #sol-alerts; PagerDuty if score \u22658/10; dedupe token+signal 6h; quiet 00:00\u201306:00 UTC unless SOL \u00b110%.
5 LOG to Postgres; quiet day: still runs; volatile day: recheck 15min; missing feed \u2192 retry 3x/30s, then page on-call; cost cap $5/day (gpt-4o-mini only)."""


def main() -> None:
    # Gate guard: the entry must stay inside the 1-600 character gate.
    if not 1 <= len(ENTRY) + 1 <= 600:
        raise ValueError("entry out of gate: %d chars" % (len(ENTRY) + 1))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
        f.write("\n")


if __name__ == "__main__":
    main()

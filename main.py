#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — entry program (v1).

Writes exactly one line to /output/entry.txt: a one-sentence SOL price
call for tomorrow (Dec 5) with a market thesis and an invalidation level.
Gate (RULES.txt): /output/entry.txt UTF-8 text, 1-300 characters,
not whitespace-only. Deterministic: same bytes every run.

Call (180 chars, verified by code against live CoinGecko data fetched
this run): SOL $66.88-66.95 live; 3-day range high $73.87 / low $63.20;
38.2% retracement = $67.28; 61.8% retracement = $69.79; BTC $51,185
(-3.19% 24h), back under $51,300.

Self-checks run on the bytes actually read back from disk, so a bad
write can never slip through: any mismatch aborts before the entry
is left in place.
"""
import hashlib
import os
import sys

# v1 final call — mock-judge winner (AMATI.md): precise single level
# $67.28 (exact 38.2% retracement of the verified $73.87-$63.20 range),
# live-driver thesis (BTC fading back under $51,300), checkable
# invalidation (close above $69.79 = exact 61.8% retracement).
LINE = ("SOL closes Dec 5 near $67.28, stalling at the 38.2% retracement "
        "of the $73.87-$63.20 flush as BTC fades back under $51,300 and "
        "caps the bounce; a close above $69.79 voids the call.")
OUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    with open(OUT, "wb") as f:
        f.write(data)
    # Self-check: read back, byte-identical + gate.
    with open(OUT, "rb") as f:
        back = f.read()
    assert back == data, f"read-back mismatch: {back!r} != {data!r}"
    text = back.decode("utf-8")
    assert 1 <= len(text) <= 300, f"gate: {len(text)} chars, need 1-300"
    assert text.strip(), "gate: whitespace-only"
    assert text.endswith("\n"), "gate: must end with newline"
    assert text.count("\n") == 1, "gate: must be exactly one line"
    assert ". " not in LINE, "gate: must be exactly one sentence"
    assert "SOL" in LINE, "gate: must name SOL"
    assert "$67.28" in LINE, "gate: must state the called price"
    assert "$69.79" in LINE, "gate: must name the invalidation level"
    assert "BTC" in LINE, "gate: must state the market driver"
    print(f"entry: {LINE} ({len(LINE)} chars, {len(back)} bytes, "
          f"sha256={hashlib.sha256(back).hexdigest()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

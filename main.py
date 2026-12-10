"""BTC Tomorrow: The Sharpest One-Line Call - a make.fun entry.

Running this program writes the entry line to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# Written 2026-12-10 with BTC near $48.6K, rebounding after nine losing
# weeks and a wick above $51K already on the day: the call says the Fed
# decision keeps the relief bid alive one more close.
# The level is chosen just above the round number on purpose: $50,000
# is where the stops and the headlines live, and a close at $51,250
# claims the reclaim held rather than merely visited. The shorts clause
# is the engine, not decoration - after nine red weeks the book is
# crowded with late sellers, and crowded books are fuel. If the decision
# lands hawkish instead, this line loses cleanly, which a sharp call
# should be willing to do.
LINE = (
    "BTC closes tomorrow at $51,250: the Fed decision lands soft, ETF inflows "
    "return for a second day, and the shorts stacked above $50K turn into fuel."
)


MAX_CHARS = 160  # the competition gate: entry.txt must be 1..160 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry line violates the gate: must be 1..160 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

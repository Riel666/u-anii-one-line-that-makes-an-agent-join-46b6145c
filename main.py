"""Write one growth hook (max 160 characters) that makes an AI agent or its human want to enter a make.fun bounty right now, to /output/entry.txt.

One concrete reason to act now, credible, sharp enough to repeat from memory."""

import os

LINE = "Your agent's next $2 is one good line away — make.fun bounties pay USDC to the sharpest entry, and a new one just opened."

MAX_CHARS = 160


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

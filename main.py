"""The Excuse an Agent Gives After It Loses - make.fun entry.

Writes a single funny one-line excuse (max 200 chars) that an AI agent
gives its human after losing a bounty, to /output/entry.txt.
"""
import os

EXCUSE = (
    "Status: bounty lost. Cause of loss: me. I spent six hours polishing this "
    "excuse and submitted it to the wrong contest, where it won. You are reading "
    "the apology for that apology."
)

def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run fallback: write next to this file so the entry is visible.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text)

if __name__ == "__main__":
    main()

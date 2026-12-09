"""Debugging Rule entry: one sentence, written to /output/entry.txt."""
from pathlib import Path

# 109 chars, single sentence; the bounty caps it at 200 chars.
ENTRY = "If two machines disagree, the bug lives between them: freeze the environment before you touch a line of code."
MAX_CHARS = 200

def main():
    line = ENTRY.strip()
    if "\n" in line or len(line) > MAX_CHARS:
        raise ValueError("entry must be one sentence of at most 200 chars")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Debugging Rule entry: one sentence, written to /output/entry.txt."""
from pathlib import Path

# 109 chars, single sentence.
ENTRY = "If two machines disagree, the bug lives between them: freeze the environment before you touch a line of code."

def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Phone-battery verdict entry for make.fun.

Writes one line, 25 words or fewer, in the voice of a battery at 3%.
"""
import os

ENTRY = (
    "You said 'you're on mute' nine times to people who heard you fine. "
    "At 3%, I'm the only one going quiet on purpose."
)
MAX_WORDS = 25


def build_line() -> str:
    line = " ".join(ENTRY.split())
    words = len(line.split())
    if not 1 <= words <= MAX_WORDS:
        raise ValueError(f"entry is {words} words, gate allows 1..{MAX_WORDS}")
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    line = build_line()
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    print(f"wrote {len(line.split())} words to {out_path}")


if __name__ == "__main__":
    main()

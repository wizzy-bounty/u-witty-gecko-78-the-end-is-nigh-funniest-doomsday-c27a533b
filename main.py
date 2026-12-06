import os
from pathlib import Path

ENTRY = "January 19, 2038, 3:14 a.m.: the world ends when every old clock rolls over at once and time files for bankruptcy."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()

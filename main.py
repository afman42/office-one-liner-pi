import os
from pathlib import Path


ENTRY_TEXT = "IT says my laptop fan screams through every call because it's the only participant who won't stay on mute."


def write_entry(output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir)


if __name__ == "__main__":
    main()

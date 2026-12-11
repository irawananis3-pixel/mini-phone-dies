import os
from pathlib import Path

ENTRY = "At 1%, my phone becomes immortal: two hours of GPS, photos, and panic. At 100%, it dies before lunch from one app."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

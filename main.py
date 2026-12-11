import os
from pathlib import Path

ENTRY = "At 1%, I become a bomb defuser: brightness down, apps closed, typing 'love you' one careful letter at a time."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

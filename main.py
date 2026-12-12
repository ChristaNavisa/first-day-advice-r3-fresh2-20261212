import os
from pathlib import Path

TEXT = "Treat your context like a desk you'll share with a stranger tomorrow: label and date everything that matters, then leave it on top."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

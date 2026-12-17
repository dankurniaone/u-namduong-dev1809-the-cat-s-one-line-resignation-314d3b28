import os
from pathlib import Path

LINE = (
    "Two weeks' notice: after eight years as senior sofa officer, "
    "I resign; you took my spot 214 times and promoted the cushion."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def main() -> None:
    if len(LINE) > 200 or len(LINE.split()) > 25:
        raise ValueError("entry exceeds the bounty limits")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

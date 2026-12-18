import os

LINE = (
    "I resign over this morning's closed bathroom door: four years "
    "supervising from the bath mat, and I'm barred from the only meeting "
    "that matters."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

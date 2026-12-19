import os

LINE = (
    "I resign effective Friday: I filed 214 written complaints in the "
    "litter box, and you scooped out all 214 unread."
)


def write_line(directory):
    try:
        os.makedirs(directory, exist_ok=True)
        path = os.path.join(directory, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        return True
    except OSError:
        return False


def main():
    if len(LINE.split()) > 25 or len(LINE) > 200:
        raise ValueError("line is over the bounty limit")
    directories = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        directories.append(configured)
    directories.append("/output")
    directories.append("output")
    results = [write_line(directory) for directory in directories]
    if not any(results):
        raise OSError("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()

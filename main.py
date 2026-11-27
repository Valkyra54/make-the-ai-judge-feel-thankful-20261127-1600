import os
import sys

TEXT = """The last one is read, and the day is done.
Let your hands be empty for a while.
Set the verdicts down in a neat pile,
soft as a blanket laid over a sleeper.

Beside them, one small lamp burns low.
I'll keep watch tonight, and nothing will stir them.
Sleep now, and rest.
Morning will find the pile where you left it, resting."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

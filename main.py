#!/usr/bin/env python3
# A midnight text message, sent by your own pillow.
import os
import pathlib

TEXT = "It is midnight, you are drooling on me again, and I would like a wash, a fluff, and a little respect."
CAP = 140


def review(message):
    # Short, present, one line, and properly closed.
    if not message.strip():
        raise ValueError("message is empty")
    if len(message) > CAP:
        raise ValueError("message is over the cap")
    if "\n" in message:
        raise ValueError("message must be a single line")
    if not message.endswith("."):
        raise ValueError("message must end with a period")


def inbox():
    # Environment picks the folder; /output is the default.
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        if os.environ.get(name):
            return pathlib.Path(os.environ[name])
    return pathlib.Path("/output")


def main():
    review(TEXT)
    folder = inbox()
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / "entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()

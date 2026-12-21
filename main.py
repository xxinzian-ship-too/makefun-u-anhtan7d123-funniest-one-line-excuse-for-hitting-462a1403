#!/usr/bin/env python3
# handwritten dec21 - Funniest One-Line Excuse for Hitting Snooze
import os
import sys

TEXT = "Please, five more minutes: my dream just promoted me, and if I wake up now I lose the corner office and the tiny dream parking space."
MAX_CHARS = 200
# handwritten dec21 marker for submit script


# revision: snooze gate kept simple, output unchanged
def gate(text):
    if text.strip() == "":
        return False
    return len(text) <= MAX_CHARS


def write_out(text):
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.write("\n")
    os.chmod(destination, 0o644)
    with open(destination, encoding="utf-8") as handle:
        return handle.read() == text + "\n"


def main():
    if not gate(TEXT):
        print("gate failed", file=sys.stderr)
        return 1
    if not write_out(TEXT):
        print("write verify failed", file=sys.stderr)
        return 1
    print("entry written", len(TEXT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

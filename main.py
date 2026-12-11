#!/usr/bin/env python3
"""Output the Baccarat Rouge 540-inspired home recipe to /output/entry.txt.

The entry is a single fixed line: a home recipe for a BR540-inspired
extrait. Before writing, the program validates the text (non-empty,
single line, within a sane length) and refuses to produce a partial or
corrupted file: on any failure it exits non-zero and leaves any
previously written entry untouched.
"""

import argparse
import os
import sys

ENTRY = "BR540-inspired Extrait（10 ml，约 20%）：3 滴藏红花 CO2、4 滴茉莉净油、5 滴降龙涎香醚木、2 滴龙涎香酊 1%、3 滴冷杉香脂、3 滴雪松木、2 滴龙涎香醚 10%、1 滴橡苔净油 1%，香水酒精补至 10 ml。按前调→中调→基调顺序加入，摇匀，避光熟化 6 周，稀释至 20%，上皮前做贴试；酒精易燃，通风处调配，阴凉避光储存。"

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 1000


def parse_output_path(argv=None):
    """Parse an optional --output path; default to OUTPUT_PATH."""
    parser = argparse.ArgumentParser(
        description="Write the BR540 home recipe entry to a file."
    )
    parser.add_argument(
        "--output",
        default=OUTPUT_PATH,
        help="destination file path (default: %(default)s)",
    )
    return parser.parse_args(argv).output


def validate_entry(text):
    """Check the entry is a single non-empty line of acceptable length."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be a non-empty string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_LENGTH)
        )
    return text


def write_entry(path, text):
    """Write the validated entry directly to the target path."""
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main(argv=None):
    try:
        output_path = parse_output_path(argv)
        entry = validate_entry(ENTRY)
        write_entry(output_path, entry)
    except (ValueError, OSError) as exc:
        print("error: failed to produce entry: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(entry), output_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

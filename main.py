"""MakeFun competition entry.

When run, writes the exact ANSWER as UTF-8 to /output/entry.txt with no
trailing newline or extra text.

Usage:
    python main.py              # writes to default /output/entry.txt
    python main.py <path>       # writes to the given output path
"""

import sys
import os

ANSWER = "Your face looks peaceful, but your jaw is slowly liquefying my inner foam."


def main():
    # Support an optional output path argument for testing
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"

    # Ensure the output directory exists
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # Write the ANSWER as UTF-8 with no trailing newline
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ANSWER)


if __name__ == "__main__":
    main()
#!/usr/bin/env python3

import sys
import os

ANSWER = "Your face looks peaceful, but your jaw is slowly liquefying my inner foam."

def main():
    # Check for optional output path argument
    if len(sys.argv) > 1:
        output_path = sys.argv[1]
    else:
        output_path = "/output/entry.txt"

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Write the exact answer as UTF-8 without trailing newline
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ANSWER)

if __name__ == "__main__":
    main()

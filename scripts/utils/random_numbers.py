#!/usr/bin/env python3
"""
Script: random_numbers.py
Description: Generate 5 random integers from 1 to 100 and write them to a text file.

Usage:
    python random_numbers.py --output_file data/utils/random_numbers.txt
"""

import argparse
import random
from datetime import datetime
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output_file",
        default="data/utils/random_numbers.txt",
        help="Path to the output text file (relative or absolute)",
    )
    args = parser.parse_args()

    # Generate 5 random numbers between 1 and 100
    numbers = [random.randint(1, 100) for _ in range(5)]

    # Build content with timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    content = f"Time: {timestamp}\n"
    content += f"5 random numbers: {', '.join(map(str, numbers))}\n"

    # Ensure parent directory exists
    output_path = Path(args.output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Write to file
    output_path.write_text(content, encoding="utf-8")

    # Print summary to stdout
    print("=" * 40)
    print("[OK] Created file successfully")
    print(f"[File] {output_path}")
    print(f"[Time] {timestamp}")
    print(f"[Numbers] {numbers}")
    print("=" * 40)


if __name__ == "__main__":
    main()


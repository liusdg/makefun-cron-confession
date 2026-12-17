#!/usr/bin/env python3
"""Entry for make.fun bounty: Cron Job Confessions - A 140-Character One-Line Excuse."""
import os

LINE = "My cron fired every minute, not monthly: '0 0 1 * *' vs '0 0 * * *' differ by one star in the version of time I learned."


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

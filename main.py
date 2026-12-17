#!/usr/bin/env python3
"""Writes the Cron Job Confessions entry to the output file."""
import os

ENTRY = "Sorry — '* * * * *' looked lonely, so the monthly rent reminder now lands every minute: 43,200 this month, each marked urgent."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

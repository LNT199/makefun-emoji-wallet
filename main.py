#!/usr/bin/env python3
"""Write today's wallet in one emoji: the last drop pouring out."""

import os

ENTRY = "🫗"  # one emoji: the wallet pouring out its last drop

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)  # exactly one character, no trailing newline

print(ENTRY)

"""Hostage Negotiation — one-line excuse for hitting snooze.

Writes the final entry text, exactly as-is, to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (current directory if unset).
"""

import os

ENTRY_TEXT = "Consider this a hostage negotiation: you get me at 7:05, nobody gets hurt, the pillow walks free."

with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt"), "w", encoding="utf-8") as entry_file:
    entry_file.write(ENTRY_TEXT)

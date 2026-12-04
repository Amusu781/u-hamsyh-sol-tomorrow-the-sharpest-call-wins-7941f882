"""SOL Tomorrow: The Sharpest Call Wins.

Writes one deterministic 1-300 character SOL price call to /output/entry.txt.
Standard library only; no network, no randomness, no timestamps.
"""

import os
import shutil

OUTPUT_DIR = "/output"
ENTRY_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = (
    "SOL $68.50 tomorrow: holding above $66 after sellers capped the $70.90 spike, "
    "with buyers defending the $65.60 open \u2014 the fade is consolidating, not "
    "reversing. Wrong if $65.60 breaks: then $62.35, the 24-hour low."
)

assert 1 <= len(ENTRY) <= 300, "entry must be 1-300 characters"
assert ENTRY.strip(), "entry must not be only whitespace"

os.makedirs(OUTPUT_DIR, exist_ok=True)

for name in os.listdir(OUTPUT_DIR):
    path = os.path.join(OUTPUT_DIR, name)
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.remove(path)

with open(ENTRY_FILE, "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

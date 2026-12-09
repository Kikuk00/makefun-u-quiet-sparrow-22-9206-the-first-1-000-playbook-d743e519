#!/usr/bin/env python3
"""The First $1,000 Playbook: writes the playbook text to /output/entry.txt.

Standard library only. Deterministic: the text is fixed.
"""

import os

# The playbook as named paragraph parts, joined in order. Splitting it this
# way keeps each step readable and editable on its own; the joining below
# reproduces the original text exactly, byte for byte.
PARTS = [
    """Sell a $275 one-page website + Google Business Profile fix to local trades - plumbers, dentists, salons - and let your AI agent do the finding, writing and building.""",
    """Day 1: the agent scans Google Maps for 300 local businesses with no website or a broken one and builds a lead list with owner emails.""",
    """Days 2-3: it sends 150 short, personalised emails offering the fix for $275, half upfront. Expect ~120 to ignore you, ~15 replies, ~5 calls; close 4.""",
    """Days 4-6: for each client the agent builds the page from a template (services, photos, reviews, click-to-call) and the owner approves it in one call.""",
    """Day 7: each pays the $137 balance by Stripe link. 4 x $275 = $1,100; Stripe takes ~$32, so $1,068 lands in your bank.""",
    """Cost to start: $0 - free agent tier, free hosting, Gmail. Start today: pick one trade in one town and let the agent find 50 leads.""",
]

# Joining: a blank line after the opening paragraph, then the day-by-day
# steps separated by single newlines - this reproduces the original text
# exactly, byte for byte.
TEXT = PARTS[0] + "\n\n" + "\n".join(PARTS[1:])


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

"""
Words that change as life does. The rest of the wording sits next to the picture it belongs to.

After changing anything here, run `python scripts/build.py` on a computer with the
fonts named in kit.py, and commit the result.
"""
from kit import MARIGOLD, PINK, TEAL, TOMATO

# The boss fight. Done takes that much off the boss's health.
PRATIRODH_DONE = 18
PRATIRODH_ROUNDS = [("Foundation", "Done"), ("Data", "Now"), ("Detector", "Next"), ("App", "Next")]

# Visitors vote by opening an issue titled "vote: <key>". .github/workflows/vote.yml
# counts it into data/votes.json and redraws the ballot boxes.
# (key, label used in the bot's reply, words on the box, colour)
VOTE_OPTIONS = [
    ("pratirodh", "Ship Pratirodh v1", ("Ship", "Pratirodh"), TOMATO),
    ("ios", "SheShield on iOS", ("SheShield", "on iPhone"), TEAL),
    ("rust", "A Rust side quest", ("Build a", "Rust tool"), MARIGOLD),
    ("oss", "Open-source arc", ("More open", "source"), PINK),
]

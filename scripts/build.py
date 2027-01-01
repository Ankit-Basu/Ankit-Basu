"""
Redraw every picture in assets/ from data/stats.json, data/votes.json and the words in the scripts.

    python scripts/fetch_stats.py   # today's numbers from GitHub
    python scripts/build.py         # redraw
    python scripts/verify.py        # check before committing
"""
import json
import os

import ballot
import banner
import boss
import city
import kit
import metro
import projects
import shops
import wins

# Words that only appear on some days. Baking them now means the daily job,
# which has no fonts, never meets one for the first time.
SOMETIMES = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", ","]
SOMETIMES_BODY = SOMETIMES + city.MONTHS + [m + " " for m in city.MONTHS] + [
    "day", "days", "vote", "votes", "No votes yet", "fix merged", "fixes merged", "fix in review", "fixes in review",
    "bug reported", "bugs reported"]
SOMETIMES_TITLE = SOMETIMES + ["We\u2019re on a roll!", "Keep building.", "Zzz. Wake me with a commit."]


def load(name):
    with open(os.path.join(kit.ROOT, "data", name), encoding="utf-8") as f:
        return json.load(f)


def main():
    stats, votes = load("stats.json"), load("votes.json")
    for phrase in SOMETIMES_BODY:
        kit.lettering("b", phrase)
    for phrase in SOMETIMES_TITLE:
        kit.lettering("d", phrase)
    banner.draw()
    shops.draw()
    projects.draw()
    city.draw(stats)
    metro.draw()
    boss.draw()
    wins.draw(stats)
    ballot.draw(votes)
    kit.save_lettering()
    files = [f for f in os.listdir(kit.ASSETS) if f.endswith(".svg")]
    print("%d pictures, %d KB" % (len(files), sum(os.path.getsize(os.path.join(kit.ASSETS, f)) for f in files) // 1024))


if __name__ == "__main__":
    main()

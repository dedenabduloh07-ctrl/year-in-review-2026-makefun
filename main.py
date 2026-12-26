"""One-line critic's review of my own 2026.

Draft idea: open like a film review with a star rating, then let the
specific details of the year (graduating, one brutal shift, a long
run of job applications) carry the joke instead of a generic roast.
"""

import os

LINE = (
    "Two stars: a fresh graduate spent 2026 applying for jobs, quit "
    "after one 13-hour shift, and called the whole season "
    "'character development' — no renewal."
)

LIMIT = 200


def main():
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

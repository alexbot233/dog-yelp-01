"""My dog's one-line Yelp review of living with me, entered in a make.fun bounty.

The grader runs this script and reads the single line written to /output/entry.txt.
This file is self-contained: it needs no network, secrets, or data outside this repo.
"""

import os


def main() -> None:
    # Default to /output as the grader expects; OUT_DIR lets local runs pick another dir.
    out_dir = os.environ.get("OUT_DIR", "/output")
    # Ensure the output directory exists first, so a fresh sandbox cannot break the write.
    os.makedirs(out_dir, exist_ok=True)

    # The one and only entry: a dog's candid take on sharing a home with a human.
    line = "One star: the walk schedule is a suggestion, the vacuum is a predator they feed, and I'm somehow the bad guy for eating a single sock."

    # Write UTF-8 so the punctuation and apostrophes stay intact for the grader.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

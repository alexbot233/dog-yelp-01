import os


def main() -> None:
    out_dir = os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    line = "One star: the walk schedule is a suggestion, the vacuum is a predator they feed, and I'm somehow the bad guy for eating a single sock."

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

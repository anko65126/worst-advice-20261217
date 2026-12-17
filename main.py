import os

LINE = (
    "My boss said never write down passwords, I would remember all 38; "
    "I remembered exactly one, the one that locked me out of the other 37."
)


def main():
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

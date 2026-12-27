import os

LINE = (
    "You wash your face nightly, your sheets weekly, and even the dog "
    "monthly, but my drool-soaked case is apparently a family heirloom."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

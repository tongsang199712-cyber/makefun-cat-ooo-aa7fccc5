import os

LINE = "Out of office: my human is on vacation, so I'm in charge now. Your email will be stalked, pounced on, and left dead on the hallway rug as a gift. You're welcome."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

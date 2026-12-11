import os

JOKE = "My phone hit 1 percent in the taxi, so the goodbye text to my sister left half typed and the rest to imagination."


def main():
    line = JOKE.strip()
    if len(line) > 140 or not line:
        raise ValueError("joke must be one line of at most 140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()

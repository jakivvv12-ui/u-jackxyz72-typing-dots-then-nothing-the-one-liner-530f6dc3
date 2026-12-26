import os

LINE = (
    "The dots typed for ages, then stopped — she was either writing a "
    "novel or deleting 'your soup needs salt' for the ninth time."
)


def main():
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters")
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

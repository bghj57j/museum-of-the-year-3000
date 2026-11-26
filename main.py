# Museum of the Year 3000 — make.fun entry
# One line: the museum label a year-3000 museum places next to an ordinary object from today.
import os

LINE = "Air fryer, c. 2024. Citizens believed it fried with air. It did not. They loved it anyway."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

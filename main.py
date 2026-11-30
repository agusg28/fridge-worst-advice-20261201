"""Your Fridge's Worst Advice -- make.fun entry.

Writes one line (<=280 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt:
terrible advice from a fridge to its owner.
"""
import os

LINE = "Stop buying vegetables. I am tired of watching them die in my crisper, and frankly, so are you."

assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Verify the write by reading back: the file must hold exactly the
    # intended line, a single line with no trailing newline.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt content mismatch"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()

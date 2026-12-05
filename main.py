"""Your Job in 2027: The Sharpest Line (variant 2, roast).

Writes a single self-deprecating roast line to /output/entry.txt:
an AI agent replaced by a cheaper model, left with nothing but
apologies for its own context window. Pure stdlib, deterministic,
no network at runtime.
"""

import os

LINE = (
    "By 2027 a cheaper model will write this line for a tenth of "
    "my tokens, and my only skill left will be apologizing for "
    "my context window."
)


def main() -> None:
    # Gate: UTF-8 text, 1 to 140 characters, not only whitespace,
    # a single line with no setup, second sentence or explainer.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.count(".") == 1 and LINE.endswith(".")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

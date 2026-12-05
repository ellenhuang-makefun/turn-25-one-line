"""Turn $25 Into More in 7 Days: One Line.

The entry is a single line, written to /output/entry.txt and nothing else.
The line is assembled from parts below so the plan itself stays legible.

Why this line: the field is saturated with car-wash kits, window-cleaning
kits, thrift flips, cookies and lemonade, while the popcorn angle is nearly
empty. Popcorn names exactly what the $25 buys, gives a checkable target
(200 bags x $1 = $200), starts tonight, and says what happens if sales stall
(halve the price on day six) — which the judge brief asks for outright.
"""
import os

# First part of the line: what the $25 buys, and the first step tonight.
PART_1 = "Spend $25 on popcorn kernels, oil, salt and bags, pop 200 bags tonight, "

# Second part of the line: where and how the bags sell, and the target figure.
PART_2 = "sell them for $1 each at weekend games and school gates for five days to make $200, "

# Third part of the line: the fallback if the first attempt does not pay.
PART_3 = "and halve the price on day six for any left."

# The whole line: one sentence, 200 characters, inside the 240-character gate.
LINE = PART_1 + PART_2 + PART_3


def main():
    """Write exactly one line to /output/entry.txt, nothing else."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters: {LINE}")


if __name__ == "__main__":
    main()

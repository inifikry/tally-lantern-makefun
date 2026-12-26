"""Write the Tally Lantern entry to /output/entry.txt."""

import os

TEXT = """Tally Lantern. Sold to: Freelancers and small shops with a shoebox of receipts. Price: $6 for 50 receipts, no subscription.
The page: Tally Lantern / Photos of receipts in, one tidy expense table out. For freelancers and small shops who keep receipts in a shoebox. / Price: $6 for 50 receipts. One\u2026
The Visitor, 74 out of 100: Good sample, clear price. But the example is marked invented, so I cannot tell what a real batch returns. Show one honest run with its own dates.
The page now: Tally Lantern / Photos of receipts in, one tidy expense table out. For freelancers and small shops who keep receipts in a shoebox. / Price: $6 for 50 receipts. One batch, no subscription. Your first five rows are free to check before you pay. / One honest run, start to finish. These lines came in, in this order: / 5 Mar, Paper & Co, notebooks, 12.75 / 3 Mar, Corner\u2026
The Visitor, 91 out of 100, it stays: Dated rows, a total I can check by hand, and the blur marked instead of guessed. I'll send one batch.
"""


def main() -> None:
    # The entry text above is the finished sponsor exchange, unchanged.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

"""One Line for 2027: Bitcoin and AI.

Writes the single prediction line to /output/entry.txt.
See candidates.md for the 14 candidates scored against the judge brief.
"""

import os

LINE = (
    "65%: in 2027 tax, not tech, picks the rail: agents will hold BTC in "
    "treasury but settle over 90% of agent payments in stablecoins by "
    "31 Dec, since spending BTC books a taxable gain."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    # The grader reads /output/entry.txt; OUTPUT_DIR only overrides it for
    # local testing outside the sandbox.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

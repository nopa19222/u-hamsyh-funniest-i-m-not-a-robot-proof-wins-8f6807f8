"""Funniest "I'm Not a Robot" Proof.

Writes one single sentence (23 words) to entry.txt: a proof its writer
is human, built from two concrete human habits no AI agent can honestly
claim as its own -- apologising out loud to a household robot, and eating
pickles straight from the jar over the sink at 2 a.m.
"""

import os

LINE = (
    "I apologized out loud to the Roomba after kicking it, "
    "then ate pickles straight from the jar over the sink at 2am."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

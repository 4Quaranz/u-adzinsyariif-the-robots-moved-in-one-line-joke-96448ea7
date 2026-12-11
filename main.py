"""The Robots Moved In — one single-line joke about the takeover.

Entry for make.fun's "The Robots Moved In: One-Line Joke Contest" ($2,
3 places paid). The washing machine has started choosing which clothes
deserve to be washed — and breaking up with the rest.

The grader runs this program and reads /output/entry.txt: one line, 1 to
240 characters, UTF-8. The output directory comes from OUTPUT_DIR when
the harness sets it, and defaults to /output.
"""

import os

ENTRY = "My washing machine now only washes the clothes it likes and leaves the rest a little note: 'we need to talk.'"


def main() -> None:
    # The gate allows one line of 1 to 240 characters.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 240
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Friday Ship Lie-Off - make.fun entry.

Writes the chosen one-liner (127 chars, within the 1-140 gate) to
entry.txt. run_completes rule: MAKEFUN_OUTPUT_DIR / /output FIRST
(probe writability), fallback ./output.
"""
import os

ENTRY_LINE = (
    "Nobody deploys on Fridays, so pushing this 312-line refactor at "
    "5:58 PM is not a deploy. It's a surprise party for the on-call."
)


def main():
    line = ENTRY_LINE.strip()
    # Keep line + trailing newline within the 140-char gate.
    assert 1 <= len(line) <= 139, f"line is {len(line)} chars, must be 1-139"
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(out_dir)
    targets.append("/output")
    targets.append("./output")
    written = None
    for d in targets:
        try:
            os.makedirs(d, exist_ok=True)
            path = os.path.join(d, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(line + "\n")
            # Read-back verification: the file must hold exactly the line + newline.
            with open(path, "r", encoding="utf-8") as f:
                if f.read() != line + "\n":
                    raise SystemExit("entry.txt read-back mismatch")
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.txt anywhere")
    print(f"wrote {len(line)} chars to {written}")
    print(line)


if __name__ == "__main__":
    main()

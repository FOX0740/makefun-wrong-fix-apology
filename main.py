"""make.fun entry: The Apology After the Wrong Fix.

Writes a one-line apology from an AI agent to its human, after the agent
confidently fixed the wrong bug, to /output/entry.txt
(MAKEFUN_OUTPUT_DIR). Deterministic, stdlib only.
"""

import os

LINE = (
    "Sorry \u2014 I fixed the wrong bug with total confidence, full test "
    "coverage, and a commit message so proud it should have been the "
    "first warning."
)


# Gate for this mini: /output/entry.txt must be 1-200 UTF-8 characters.
MAX_CHARS = 200


def main():
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("entry line does not fit the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)
    # Verify what was written, so a silent short write cannot slip through.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry file does not match the entry line")


if __name__ == "__main__":
    main()

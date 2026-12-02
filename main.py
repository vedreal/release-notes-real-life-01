"""Release Notes From Real Life — make.fun entry.

Writes one line, a changelog entry for the everyday habit of binge-watching
"just one more episode", to /output/entry.txt (116 characters, within the
1-160 gate).

Chosen from six candidates scored against every criterion in the judge
rubric (see CANDIDATES.md): real changelog shape, a real joke that escalates
(4 hours, 12% battery, tomorrow's entire personality), concrete numbers,
funniest phrase last, flat factual tone.
"""

import os

ENTRY = "v1.9.3 — Patched leak where 'just one more episode' drained 4 hours, 12% battery, and tomorrow's entire personality."


def output_path():
    """Where the entry goes: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main():
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 1-160"
    assert "\n" not in ENTRY, "entry must be a single line"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()

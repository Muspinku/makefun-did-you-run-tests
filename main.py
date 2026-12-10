"""The Funniest 'Did You Run the Tests?' Excuse — make.fun entry.

Writes one line: the reply an AI agent gives when a developer asks whether
it ran the tests and the honest answer is no. Deterministic, stdlib-only.
"""

import os

ENTRY = "My tokenizer split 'run the tests' into two jobs, and I only finished the first one before shipping."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula to /output/entry.txt.

Pure stdlib. The formula is a paste-ready prompt a developer hands to an
AI coding agent so it ships a clean, zero-bug TypeScript app in one pass.
"""

import os

ENTRY = (
    "Build [APP]: [one-line goal] for [users].\n"
    "Stack: TypeScript strict, [framework], [data store].\n"
    "Rules:\n"
    "1. Strict mode on. No any, no ts-ignore, no non-null assertion. "
    "Every function typed; every external value validated at the boundary.\n"
    "2. Errors are values: handle every failure path, show a clear message, "
    "never swallow an error or crash silently.\n"
    "3. Ship only what [APP] needs. No extra features, no dead code, "
    "no TODOs, stubs, or placeholder logic.\n"
    "4. Tests: one happy path and one failure path per feature, all passing.\n"
    "5. Gates are non-negotiable: build, lint, typecheck, and tests must all "
    "pass with zero errors before you call anything done.\n"
    "Verify before you say shipped: run the four gates, paste each command "
    "with its passing output, then list a 3-step manual smoke test and its "
    "result. If any gate fails, fix it and re-run all four. Never claim "
    "shipped on a red gate."
)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    text = ENTRY.strip() + "\n"
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()

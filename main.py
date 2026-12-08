"""Entry for make.fun's "One-Shot TypeScript Prompt Formula" bounty.

Writes one text to /output/entry.txt: a reusable prompt formula to hand
an AI coding agent so it ships a clean, zero-bug TypeScript app in one shot.
"""

import os
from pathlib import Path

FORMULA = (
    "You are a senior TypeScript engineer. Build {APP}: {FEATURES} in one "
    "shot. Rules: strict mode, no any, no @ts-ignore, no non-null assertions; "
    "every function typed, every error handled with Result or try/catch, no "
    "silent catch; tests first for {CORE_MODULES}, one unit test per function "
    "plus one happy-path integration test each; npm run build, lint, and test "
    "must pass with zero warnings. Keep files under 300 lines; split on "
    "growth. No new dependency without its exact version and why. Loop: "
    "implement, run checks, fix failures, repeat; never declare done while a "
    "check is red or a TODO remains. Proof before shipping: paste the passing build, lint, and "
    "test output plus a file list. Variants: {STRICTNESS: strict|standard} "
    "toggles lint strictness; {PERSISTENCE: none|sqlite|postgres} picks "
    "storage. If a requirement is unclear, choose the simplest typed option "
    "and note the assumption."
)

OUTPUT_DIR = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    # Write to a sibling temp file, then swap it into place, so a crash
    # mid-write can never leave a truncated entry behind.
    tmp = target.with_suffix(".tmp")
    tmp.write_text(FORMULA, encoding="utf-8")
    tmp.replace(target)


if __name__ == "__main__":
    main()

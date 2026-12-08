"""Write the one-shot TypeScript prompt formula to entry.txt.

The program holds the formula as a list of lines, joins them, and
writes the result to the path the harness reads. No network, no
dependencies beyond the standard library.
"""

import os


FORMULA_LINES = [
    "You are a senior TypeScript engineer. Build [APP]: [ONE-LINE GOAL].",
    "",
    "Rules. All non-negotiable:",
    "- strict mode on; no any, no @ts-ignore, no unchecked casts.",
    "  Type every public boundary.",
    "- Every failure path returns a typed Result or throws a named",
    "  error. Never swallow an error.",
]
FORMULA_LINES += [
    "- Write a failing test first for each feature, then code until",
    "  it passes.",
    "- One job per module. No dead code, no placeholder logic.",
    "",
    "Ship gate. Run all of these before you call the app done:",
    "1. npm run build exits 0, zero warnings.",
    "2. npm run lint and npm run test exit 0.",
    "3. Run the app end to end; paste the exact commands and",
    "   their output.",
    "",
    "If any gate fails, fix the cause, rerun every gate, show the",
    "new output. Never claim done without proof.",
    "",
    "Variants: use [SHORT] to drop the test-first rule for a spike;",
    "use [STRICT] to forbid a new dependency unless you name the",
    "reason for it.",
]


def build_formula() -> str:
    """Join the formula lines into the exact text the judge reads."""
    return "\n".join(FORMULA_LINES) + "\n"


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = build_formula()
    if not text.strip():
        raise SystemExit("formula is empty")
    if len(text) > 1000:
        raise SystemExit("formula exceeds the 1000 character gate")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

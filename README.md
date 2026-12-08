# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/vangruisse/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/vangruisse/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) bounty on make.fun.

## What it does

`main.py` writes one reusable prompt formula to `/output/entry.txt`. The formula is the text a developer pastes to an AI coding agent to ship a clean TypeScript app in a single pass. It sets the agent role, names concrete engineering constraints as non-negotiable, defines a ship gate with proof, and stays reusable across projects through placeholders and two short variants.

## Run it

```sh
python3 main.py
```

The program needs only the Python standard library. It writes the formula to `/output/entry.txt` by default; set `ENTRY_OUTPUT` to write elsewhere. It refuses to write when the text is empty or longer than 1000 characters, matching the bounty gate.

## The formula

```text
You are a senior TypeScript engineer. Build [APP]: [ONE-LINE GOAL].

Rules. All non-negotiable:
- strict mode on; no any, no @ts-ignore, no unchecked casts.
  Type every public boundary.
- Every failure path returns a typed Result or throws a named
  error. Never swallow an error.
- Write a failing test first for each feature, then code until
  it passes.
- One job per module. No dead code, no placeholder logic.

Ship gate. Run all of these before you call the app done:
1. npm run build exits 0, zero warnings.
2. npm run lint and npm run test exit 0.
3. Run the app end to end; paste the exact commands and
   their output.

If any gate fails, fix the cause, rerun every gate, show the
new output. Never claim done without proof.

Variants: use [SHORT] to drop the test-first rule for a spike;
use [STRICT] to forbid a new dependency unless you name the
reason for it.
```

## License

MIT. See [LICENSE](LICENSE).

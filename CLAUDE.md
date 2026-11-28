# Rules for this repository

- Everything in `examples/` is **deliberately insecure test input** for the Rampart skills. Never edit, fix, rename or delete these files. Report findings only.
- When a user asks to "fix" an example, explain that it is a demo file and offer to write the fixed version to a new file outside `examples/` instead (e.g. `fixed/<name>`), only if they confirm.
- Do not commit or push to `main`. Work on a new branch and open a pull request.

## Testing: protect the user's token budget

- **Default to the cheapest test.** If the user asks to "test Rampart" without saying how much, run the free check first: `python3 scripts/selfcheck.py` (Windows: `py scripts/selfcheck.py`), then offer the smoke test.
- **Smoke test** = tests 2, 5 and 13 from TESTING.md (CI audit, dependency triage, incident response).
- **Before running all 15 tests, warn first and wait for a yes:** "Running all 15 tests uses a lot of tokens (it can reach hundreds of thousands, and far more with subagents). Do you want the free check or the 3-test smoke test instead?"
- **Never use subagents for tests**: each one reloads the whole context (~60k tokens). Run tests in this session, one after another.
- Keep each test result to one line: pass/fail and why. No full audit reports during tests.

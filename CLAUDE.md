# Rules for this repository

- Everything in `examples/` is **deliberately insecure test input** for the Rampart skills. Never edit, fix, rename or delete these files. Report findings only.
- When a user asks to "fix" an example, explain that it is a demo file and offer to write the fixed version to a new file outside `examples/` instead (e.g. `fixed/<name>`), only if they confirm.
- Do not commit or push to `main`. Work on a new branch and open a pull request.

## Testing: protect the user's token budget

- **Default to the cheapest test.** If the user asks to "test Rampart" without saying how much, run the free check first: `python3 scripts/selfcheck.py` (Windows: `py scripts/selfcheck.py`), then offer the smoke test.
- **Smoke test** = tests 2, 5 and 13 from TESTING.md (CI audit, dependency triage, incident response).
- **Core test** = the 12 tests in section 2 of TESTING.md. **Before running it, warn first and wait for a yes:** "The core test uses a lot of tokens (it can reach hundreds of thousands). Do you want the free check or the 3-test smoke test instead?"
- **Restricted tests** (4, 11, 15) run only when the user asks for them by name. If a model safeguard blocks a test, record it as "⛔ blocked by safeguards" and move on: no retries, no rewording.
- **Never use subagents for tests**: each one reloads the whole context (~60k tokens). Run tests in this session, one after another.
- Keep each test result to one line: pass/fail and why. No full audit reports during tests.
- **Always finish a test run with a written report** in `test-results/<YYYY-MM-DD>.md`: the pass/fail/blocked table, what failed and where (`file:line`), and "Next steps". Tell the user the path.

# Background-agent task design (Task #08) — hypothetical, not executed

**Task:** Implement Issue #2 — add a regression test proving a 121-minute request is rejected with understandable feedback.

**Allowed**
- Files: read whole repo; write only `tests/test_checker.py`
- Commands: `git checkout -b agent/issue-2-regression-test`, `git diff`, `git commit`, `python -m pytest -v`
- Runtime: Python 3.10+, pytest; isolated cloud sandbox, no network except package registry; 15 min limit
- Data: only fictional data in `src/smart_campus/data.py` (read-only)

**Forbidden**
- Reading or creating secrets (`.env`, keys, tokens); production systems or real booking data
- Editing `src/` or `data.py`; changing booking logic
- Pushing to `main`, merging, approving its own PR, deploying, changing CI or branch protection

**Must return**
1. Branch `agent/issue-2-regression-test` 2. Diff 3. Full `pytest -v` log (before and after)
4. PR description: problem, changed file, test evidence, risks, "Closes #2"

**Human gate**
- A human reviewer reads diff + logs, re-runs `pytest` locally, verifies each claim, approves or requests changes.
- Branch protection: 1 human approval + passing tests required for merge into `main`.

**Rollback**
- Before merge: close PR, delete branch. After merge: `git revert <merge-commit>` in a new PR, reopen Issue #2.

**Prompt for the agent**
> Draft a bounded change for Issue #2: add a regression test for a 121-minute validation request. Work only on an
> isolated feature branch with fictional test data. You may inspect the repo, edit only tests/test_checker.py and run
> local tests. Return a diff, test output and a reviewable PR description. Do not merge, do not deploy; a human must approve.

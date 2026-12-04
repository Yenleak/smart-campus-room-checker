# AI-agent review log (Task #07) — simulated, read-only

**Run by:** Saken Meiirzhan (24B031991)

**Tool:** Claude (Anthropic), model Claude Opus 5.5 (`claude-opus-5-5`), claude.ai — used read-only on the PR diff
(`git diff main...fix/duration-feedback`). No code was changed by the reviewer roles.
**Prompt used:** "Review this diff read-only as three reviewers: security, performance, tests. For each finding give
file:line, severity (high/medium/low/info) and evidence. Do not suggest changes outside the issue scope."

| # | Role | Finding | Evidence (file:line) | Severity | Status | How verified |
|---|---|---|---|---|---|---|
| 1 | Security | User value is interpolated into the message; could it inject anything? | checker.py:40 | info | **Unsupported** | `duration_minutes` is an `int` (CLI does `int()`); `'121; rm -rf /'` → "Invalid input", exit 2 (`evidence/ai-review-verification.txt`) |
| 2 | Security | No secrets or new permissions in diff; `.env` is ignored | .gitignore | info | **Confirmed (no issue)** | `git status --ignored` shows `!! .env`; diff has no credentials |
| 3 | Performance | Huge duration might build a huge `timedelta` / slow loop | checker.py:55 | info | **Unsupported** | validation returns before `timedelta`; 1 000 000 000 min returns instantly with the new message |
| 4 | Performance | `set(blocked_rooms)` rebuilt each call | checker.py:52 | low | **Confirmed, out of scope** | true, but code unchanged by PR and negligible for 1 room; not fixed (scope rule) |
| 5 | Tests | "(2 hours)" hard-coded; wrong if `MAX_DURATION_MINUTES` changes | checker.py:41 | low | **Confirmed** | read code; no test covers a changed constant → raised to author |
| 6 | Tests | Order of checks (validation before blocked/overlap) was untested | test_checker.py:40 | medium | **Confirmed → fixed** | added `test_ac6_long_duration_rejected_before_room_checks`, passes |
| 7 | Tests | No CLI-level test of the printed message | cli.py | low | **Unverified** | only manual CLI runs in `after.txt`; suggest follow-up issue |
| 8 | Tests | Non-integer input (121.5) may crash | cli.py:17 | low | **Unsupported** | returns "Invalid input…", exit 2 |

**Rule followed:** no AI claim accepted without running code or a test. Unsupported claims are kept in the log, not acted on.

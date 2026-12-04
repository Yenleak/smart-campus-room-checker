# AI-Driven Software Engineering — Practice #13 (Team Workflow and Collaboration)

**Email subject:** `AI-Driven Software Engineering Practice #14, `
**To:** kibo.kz.contact.01@gmail.com **Class time / day:** __Friday 14:00-17:00____

## 1. Team (min 2, max 5 — recommended 2–3, rotate roles)
| Member | ID | Role (contribution) | Links (PRs / commits / reviews) |
|---|---|---|---|
| Sailaukhan Yenglik | 24B031989 | Author: repo setup, README/.gitignore, Issue #1, fix branch, commits, PR, merge | |
| Kenesov Miras | 24B031843 | Reviewer/tester: Issue #2, human code review on GitHub, test table, screenshots | |
| Saken Meiirzhan | 24B031991 | AI-review lead (security/performance/tests), background-agent safeguards plan, final report | |

## 2. AI tool
Claude (Anthropic), model Claude Opus 5.5 (`claude-opus-5-5`), claude.ai.

## 3. Repository
- Repo: `https://github.com/<user>/smart-campus-room-checker` (public, fictional data only)
- Baseline commit: `<id of "chore: baseline…">` Final commit on main: `<merge commit id>`
- README with setup/test steps ✔ · `.gitignore` excludes `.env`, keys, `__pycache__`, `.pytest_cache` ✔ (verified: `.env` shown as ignored)

## 4. Issues
- **#1** Improve feedback for duration > 120 — owner Sailaukhan Yenglik — labels bug, ux, validation
- **#2** Regression test for 121 min — owner Kenesov Miras — labels test, regression
Full text and acceptance criteria: `docs/issues.md`.

## 5. Branch, commits, PR
- Branch: `fix/duration-feedback` (no direct push to main)
- Commit: `fix(validation): clear feedback for duration > 120 minutes` (Refs #1, closes #2)
- PR #___ — description: `docs/PULL_REQUEST.md`

## 6. Test table (Task #04) — observed results from real runs
Command: `python -m pytest -v` → baseline **8 passed**, after fix **10 passed**. Logs: `docs/evidence/`.

| # | Case | AC | Expected | Observed (after) | Pass |
|---|---|---|---|---|---|
| 1 | 0 min | AC2/AC6 | rejected, clear message | "Duration must be greater than 0 minutes." | ✔ |
| 2 | 120 min | AC2 | available | "Room A101 is available from 15:00 to 17:00." | ✔ |
| 3 | 121 min | AC2/AC6 | rejected, explains limit | "Duration of 121 minutes is too long. Bookings can be at most 120 minutes (2 hours)…" | ✔ |
| 4 | Overlap 10:30–11:30 | AC3 | unavailable | "…overlaps a booking from 10:00 to 11:00." | ✔ |
| 5 | Blocked room C303 | AC4 | unavailable | "Room C303 is blocked and unavailable." | ✔ |
| 6 | Adjacent 11:00–13:00 | AC3 | available | "Room A101 is available from 11:00 to 13:00." | ✔ |
| 7 | Past start | AC1 | rejected | "Start time must be in the future." | ✔ |
| 8 | Bad input "tomorrow" | AC6 | understandable error | "Invalid input: use YYYY-MM-DDTHH:MM…" | ✔ |
| 9 | Bookings unchanged | AC5 | identical before/after | `test_ac5_bookings_unchanged` passed | ✔ |

## 7. Reviews
- Human review: `docs/code-review.md` (filled by teammate on GitHub)
- AI review log (security / performance / tests, confirmed/unverified/unsupported): `docs/ai-review-log.md`
- Background-agent safeguards plan: `docs/background-agent-task.md`

## 8. Review decision checklist (Task #09)
| Gate | Status |
|---|---|
| Issue clear and linked to PR | ☐ |
| Diff focused, no secrets/unrelated changes | ✔ (3 files: code, tests, evidence) |
| Required tests pass, evidence visible | ✔ 10/10 |
| Reviewer questions answered | ☐ |
| Human reviewer approved | ☐ |
| **Decision** | ☐ MERGE ☐ NO MERGE — blocker: ______ |

## 9. Evidence matrix
| Issue | Branch | Commit | PR | Reviewer | Test result | Merge status |
|---|---|---|---|---|---|---|
| #1, #2 | fix/duration-feedback | `<id>` | #___ | Kenesov Miras | 10 passed | ______ |

Screenshots to attach: issue board/list, PR conversation with review, before/after terminal output, final `git log --oneline --graph`.
_Only fill rows for steps actually completed._

## 10. Reflection
Writing the issue first forced us to state the acceptance criteria, so the change stayed small: only the message text
changed and booking logic was not touched. The second pair of eyes caught that "(2 hours)" was hard-coded next to a
constant, and the AI review suggested testing the order of checks, which became a real regression test. Equally useful
was what we rejected: three AI claims (injection, huge-duration slowdown, crash on 121.5) were disproved by running
the code, which showed why AI findings must be verified. Branch + PR + approval meant nothing reached `main` unreviewed.

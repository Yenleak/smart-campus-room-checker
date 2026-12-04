# PR: fix(validation): clear feedback for duration > 120 minutes

**Branch:** `fix/duration-feedback` → `main` **Refs** #1 · **Closes** #2

## Problem
A 121-minute request printed `Invalid duration.`, which does not explain the limit (AC6).

## Changes
| File | Change |
|---|---|
| `src/smart_campus/checker.py` | Message for `duration > 120` now names the value and the 120-min max |
| `tests/test_checker.py` | +2 regression tests (121-min wording; validation precedes room checks) |

Booking logic, overlap rule and `data.py` are **not** changed.

## Test evidence
`python -m pytest -v` → before: 8 passed · after: 10 passed (`docs/evidence/before.txt`, `after.txt`)

| Input | Before | After |
|---|---|---|
| 121 min | `Invalid duration.` | `Duration of 121 minutes is too long. Bookings can be at most 120 minutes (2 hours); please choose a shorter duration.` |
| 120 min | available | available |
| 0 min | `Duration must be greater than 0 minutes.` | unchanged |

Screenshots: _attach before/after terminal screenshots here_.

## Risks
- Low. Text-only change; callers that matched the exact string `Invalid duration.` would break (none in repo — checked with `grep -rn "Invalid duration" .`).
- "(2 hours)" is hard-coded next to `MAX_DURATION_MINUTES` (see review).

## Checklist
- [x] Linked issues · [x] Focused diff · [x] No secrets · [x] Tests pass · [ ] Human approval (teammate)

# Issues (copy into GitHub → Issues → New issue)

---
## Issue #1 — Improve feedback for invalid duration > 120 minutes
**Labels:** `bug`, `ux`, `validation` **Owner:** Sailaukhan Yenglik (author) **Status:** To do → In progress → Done

**Current behavior**
Requesting room A101 at 2026-12-01 15:00 for 121 minutes prints `Invalid duration.`
The user is not told what is wrong or what the limit is (violates AC6).

**Steps to reproduce**
```
PYTHONPATH=src python -m smart_campus.cli A101 2026-12-01T15:00 121
```

**Expected behavior**
The request is still rejected (AC2), but the message names the requested duration, states the
120-minute maximum and tells the user what to do.

**Acceptance criteria**
- [ ] 121 minutes → unavailable, message contains "121 minutes" and "at most 120 minutes"
- [ ] 120 minutes still allowed; 0 minutes still rejected with its own message
- [ ] Booking decisions (overlap, blocked room, adjacent intervals) unchanged
- [ ] Fictional booking data unchanged (AC5)

**Scope:** message text only in `validate_request`. Related: #2

---
## Issue #2 — Add regression test for a 121-minute request
**Labels:** `test`, `regression` **Owner:** Kenesov Miras (reviewer/tester) **Status:** To do → Done

**Problem:** No test checks the *wording* of the >120 feedback, so it could silently regress.

**Acceptance criteria**
- [ ] Test asserts a 121-minute request is rejected with an understandable message
- [ ] Test asserts the duration message wins over blocked-room / overlap messages
- [ ] Whole suite passes with `python -m pytest -v`

Related: #1. Blocked by: none.

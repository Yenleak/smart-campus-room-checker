# AI-agent review log (Task #07) — simulated, read-only

**Run by:** Saken Meiirzhan (24B031991)

This review was conducted in **read-only mode**. The changes are limited to improving the validation message when a booking duration exceeds 120 minutes.

## **1. Security Reviewer**

PASS — No findings

| File / line                         | Severity | Evidence                                                                                                                                                                 |
| ----------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `src/smart_campus/checker.py:39–43` | Info     | The message is constructed using `duration_minutes` and `MAX_DURATION_MINUTES`. No changes affect authentication, authorization, access control, or security boundaries. |

**Conclusion:** No security vulnerabilities introduced by this diff.

## **2. Performance Reviewer**

PASS — No findings

| File / line                         | Severity | Evidence                                                                                                                                                                       |
| ----------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `src/smart_campus/checker.py:39–43` | Info     | String formatting occurs only when the duration exceeds the limit. The implementation uses simple f-strings without additional loops, database queries, or network operations. |

**Conclusion:** No meaningful performance impact.

## **3. Test Reviewer**

PASS — No findings

| File / line                   | Severity | Evidence                                                                                                                                         |
| ----------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `tests/test_checker.py:31–35` | Info     | Verifies that a 121-minute booking is rejected and that the error message includes both the requested duration and the maximum allowed duration. |
| `tests/test_checker.py:37–39` | Info     | Verifies that the expected validation message is returned for different rooms (`C303` and `A101`) when the duration is 121 minutes.              |

**Conclusion:** The new tests cover message clarity and verify that duration validation works independently of room selection.

## **Final Summary**

**Security**

PASS

**Performance**

PASS

**Test**

PASS

**Findings by severity**

- High: 0
- Medium: 0
- Low: 0
- Info: 3 observations

**Recommendation: APPROVE**

The diff appears safe, focused, and consistent with the stated requirement. The new tests adequately verify the improved validation message for booking durations exceeding 120 minutes.

**Scope limitation:** This review is based exclusively on the supplied diff. No tests were executed, and the rest of the repository was not inspected.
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

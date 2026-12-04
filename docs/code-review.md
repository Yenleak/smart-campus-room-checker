# Human code review (Task #06)

**Reviewer:** Kenesov Miras (24B031843)  **Author:** Sailaukhan Yenglik (24B031989)  **PR #:** 2

| Area | Check | Result |
|---|---|---|
| Correctness | 121 rejected with clear message, 120 allowed, 0 has its own message | ✔ |
| Tests | Old 8 + new 2 tests pass | ✔ |
| Security | No secrets, input converted to int, no new permissions | ✔ |
| Maintainability | Small diff (2 code files), readable message | ✔ after fix |

**Comments**
1. checker.py:41 — "(2 hours)" was hard-coded next to MAX_DURATION_MINUTES; message would be wrong if the limit changed.
2. test_checker.py:33 — asked whether substring assertions are intentional.

**Author responses**
1. Agreed; removed "(2 hours)" in commit eccf3b2, so the message always follows MAX_DURATION_MINUTES.
2. Yes, intentional: the test checks the key facts (requested value and the 120-minute limit), not exact wording.

**Decision:** ✔ Approve — Issue #1 acceptance criteria met, tests pass, review comments resolved.

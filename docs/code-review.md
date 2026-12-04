# Human code review (Task #06)

> ⚠️ This must be done by a **teammate on GitHub** (PR → Files changed → Review changes).
> The comments below are an example of what substantive comments look like; the reviewer writes their own,
> then pastes the real ones and the decision here. Do not submit this file unedited.

**Reviewer:** Kenesov Miras  **Author:** Sailaukhan Yenglik  **PR #:** ___

| Area | Check | Result |
|---|---|---|
| Correctness | Satisfies Issue #1 AC (121 rejected, 120 allowed, 0 own message) | ☐ |
| Tests | Old 8 + new 2 pass locally | ☐ |
| Security | No secrets, no unsafe input, no new permissions | ☐ |
| Maintainability | Small diff, readable message, docs | ☐ |

**Example comments (min. 2):**
1. `checker.py:41` — "(2 hours)" is hard-coded while the limit is `MAX_DURATION_MINUTES`. If the limit changes the text lies. Derive it or drop it?
2. `test_checker.py:33` — the test checks substrings; is that intended so wording can be polished without breaking it? Please add a comment.
3. Question: does any other part of the app compare against the old string `Invalid duration.`?

**Author responses:** 1. ______ 2. ______ 3. ______
**Decision:** ☐ Approve ☐ Request changes ☐ Reject — justification: ______

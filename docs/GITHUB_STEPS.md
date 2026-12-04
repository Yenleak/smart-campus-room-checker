# What to do on GitHub (≈20 min)

1. Create an empty **public** repo `smart-campus-room-checker` on GitHub (no README).
2. Unzip this project, then:
   ```bash
   cd smart-campus-room-checker
   git remote add origin https://github.com/<user>/smart-campus-room-checker.git
   git push -u origin main
   git push -u origin fix/duration-feedback
   ```
   Re-commit under your own name first if needed: `git config user.name "..."; git config user.email "..."`.
3. Settings → Branches → protect `main`: require PR + 1 approval.
4. Issues → create #1 and #2 from `docs/issues.md`; assign owners, labels; add to a Projects board.
5. Pull requests → New: `fix/duration-feedback` → `main`; paste `docs/PULL_REQUEST.md`; attach screenshots of
   `docs/evidence/before.txt` / `after.txt` runs; request review from teammate.
6. Teammate: Files changed → 2+ comments → Approve / Request changes. Author replies (and fixes "(2 hours)" if asked).
7. After approval and green tests → **Merge**. Issues #1/#2 close. Screenshot `git log --oneline --graph --all`.
8. Fill blanks in `docs/REPORT.md` (IDs, PR #, links), screenshot everything, email with the subject line.

# Smart Campus Room Availability Checker

Practice project for **AI-Driven Software Engineering, Lesson #13 (Team Workflow and Collaboration)**.
All bookings and rooms are fictional.

## Setup
Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pytest
```

## Run tests
```bash
python -m pytest -v
```

## Run the checker
```bash
PYTHONPATH=src python -m smart_campus.cli A101 2026-12-01T15:00 60
PYTHONPATH=src python -m smart_campus.cli A101 2026-12-01T15:00 121
```
(Windows PowerShell: `$env:PYTHONPATH="src"` first.)

## Acceptance criteria
- AC1 start time is in the future
- AC2 duration is > 0 and <= 120 minutes
- AC3 overlapping bookings are unavailable
- AC4 blocked room is unavailable
- AC5 result is clear; bookings remain unchanged
- AC6 invalid inputs show understandable feedback

## Workflow
Issue -> branch -> commit -> pull request -> review -> tests -> merge. Direct pushes to `main` are not allowed.

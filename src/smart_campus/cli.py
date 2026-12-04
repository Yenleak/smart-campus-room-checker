"""Command-line entry point: python -m smart_campus.cli A101 2026-12-01T11:00 60"""
import sys
from datetime import datetime

from .checker import check_availability
from .data import BLOCKED_ROOMS, BOOKINGS, NOW


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("Usage: python -m smart_campus.cli ROOM YYYY-MM-DDTHH:MM DURATION_MINUTES")
        return 2
    room, start_text, duration_text = argv
    try:
        start = datetime.fromisoformat(start_text)
        duration = int(duration_text)
    except ValueError:
        print("Invalid input: use YYYY-MM-DDTHH:MM for time and a whole number of minutes.")
        return 2
    result = check_availability(room, start, duration, BOOKINGS, BLOCKED_ROOMS, NOW)
    print(result.message)
    return 0 if result.available else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Room availability rules for the Smart Campus practice project.

All data used with this module is fictional.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Iterable

MAX_DURATION_MINUTES = 120


@dataclass(frozen=True)
class Booking:
    room: str
    start: datetime
    end: datetime


@dataclass(frozen=True)
class Result:
    available: bool
    message: str


def _overlaps(start: datetime, end: datetime, booking: Booking) -> bool:
    # Half-open intervals: [start, end). Adjacent bookings do not overlap.
    return start < booking.end and booking.start < end


def validate_request(start: datetime, duration_minutes: int, now: datetime) -> str | None:
    """Return an error message for invalid input, or None if input is valid."""
    if start <= now:
        return "Start time must be in the future."
    if duration_minutes <= 0:
        return "Duration must be greater than 0 minutes."
    if duration_minutes > MAX_DURATION_MINUTES:
        return (
            f"Duration of {duration_minutes} minutes is too long. "
            f"Bookings can be at most {MAX_DURATION_MINUTES} minutes (2 hours); "
            f"please choose a shorter duration."
        )
    return None


def check_availability(
    room: str,
    start: datetime,
    duration_minutes: int,
    bookings: Iterable[Booking],
    blocked_rooms: Iterable[str],
    now: datetime,
) -> Result:
    """Check whether a room is available. Never modifies the bookings."""
    error = validate_request(start, duration_minutes, now)
    if error:
        return Result(False, error)

    if room in set(blocked_rooms):
        return Result(False, f"Room {room} is blocked and unavailable.")

    end = start + timedelta(minutes=duration_minutes)
    for booking in bookings:
        if booking.room == room and _overlaps(start, end, booking):
            return Result(
                False,
                f"Room {room} is unavailable: it overlaps a booking "
                f"from {booking.start:%H:%M} to {booking.end:%H:%M}.",
            )
    return Result(True, f"Room {room} is available from {start:%H:%M} to {end:%H:%M}.")

"""Fictional sample data. Do not replace with real bookings."""
from datetime import datetime

from .checker import Booking

NOW = datetime(2026, 12, 1, 8, 0)

BOOKINGS = (
    Booking("A101", datetime(2026, 12, 1, 10, 0), datetime(2026, 12, 1, 11, 0)),
    Booking("A101", datetime(2026, 12, 1, 13, 0), datetime(2026, 12, 1, 14, 30)),
    Booking("B202", datetime(2026, 12, 1, 9, 0), datetime(2026, 12, 1, 10, 0)),
)

BLOCKED_ROOMS = frozenset({"C303"})

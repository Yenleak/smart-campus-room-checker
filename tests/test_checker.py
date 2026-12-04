from datetime import datetime

from smart_campus.checker import check_availability
from smart_campus.data import BLOCKED_ROOMS, BOOKINGS, NOW

T = lambda h, m=0: datetime(2026, 12, 1, h, m)


def check(room, start, minutes):
    return check_availability(room, start, minutes, BOOKINGS, BLOCKED_ROOMS, NOW)


def test_ac1_past_start_rejected():
    r = check("A101", datetime(2026, 11, 30, 9, 0), 60)
    assert not r.available and "future" in r.message


def test_ac2_zero_duration_rejected():
    r = check("A101", T(15), 0)
    assert not r.available and "greater than 0" in r.message


def test_ac2_120_minutes_allowed():
    assert check("A101", T(15), 120).available


def test_ac2_121_minutes_rejected():
    assert not check("A101", T(15), 121).available


def test_ac6_121_minutes_message_is_understandable():
    # Regression test for Issue #2 (fixes feedback described in Issue #1)
    r = check("A101", T(15), 121)
    assert not r.available
    assert "121 minutes" in r.message
    assert "at most 120 minutes" in r.message
    assert r.message != "Invalid duration."


def test_ac6_long_duration_rejected_before_room_checks():
    # Validation feedback wins even for a blocked room or an overlapping slot
    assert "at most 120 minutes" in check("C303", T(15), 121).message
    assert "at most 120 minutes" in check("A101", T(10), 121).message


def test_ac3_overlap_unavailable():
    r = check("A101", T(10, 30), 60)
    assert not r.available and "overlaps" in r.message


def test_ac3_adjacent_intervals_available():
    assert check("A101", T(11), 120).available   # 11:00-13:00 touches both bookings
    assert check("A101", T(9), 60).available     # 09:00-10:00 ends when booking starts


def test_ac4_blocked_room_unavailable():
    r = check("C303", T(15), 30)
    assert not r.available and "blocked" in r.message


def test_ac5_bookings_unchanged():
    before = tuple(BOOKINGS)
    check("A101", T(10, 30), 60)
    check("A101", T(15), 121)
    check("A101", T(15), 60)
    assert tuple(BOOKINGS) == before

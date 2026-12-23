"""Tests for rules.py (Scenario C: School trip).

Line format: ((inputs), expected result),  # TC1
Run with: python test_rules.py (or: pytest)
"""

from rules import can_book, booking_status

# can_book(booked_seats, days_before_trip)
# TC1-TC2: the last free seat (44) and a full bus (45)
LIMIT_CASES = [
    ((44, 10), "booked"),        # TC1
    ((45, 10), "waiting_list"),  # TC2
]

# booking_status(has_consent, hours_since_booking)
# TC3-TC4: one hour before 48 hours, and exactly at 48 hours
SPECIAL_CASES = [
    ((False, 47), "held"),       # TC3
    ((False, 48), "cancelled"),  # TC4
]


def test_limit_cases():
    for inputs, expected in LIMIT_CASES:
        assert can_book(*inputs) == expected


def test_special_cases():
    for inputs, expected in SPECIAL_CASES:
        assert booking_status(*inputs) == expected


if __name__ == "__main__":
    failed = 0
    for name, func, cases in [
        ("can_book", can_book, LIMIT_CASES),
        ("booking_status", booking_status, SPECIAL_CASES)
    ]:
        for inputs, expected in cases:
            actual = func(*inputs)
            ok = actual == expected
            failed += not ok
            print(("PASS" if ok else "FAIL"),
                  f"{name}{inputs}: expected {expected!r}, got {actual!r}")
    print("All tests passed" if failed == 0 else f"{failed} test(s) failed")

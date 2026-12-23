# Bug Report

## Bug 1: booking_status does not cancel at 48 hours

Found by: Atheer (QA Tester)

Test case: TC4 → booking_status(False, 48)

Expected: "cancelled"

Actual: "held"

Issue: #4

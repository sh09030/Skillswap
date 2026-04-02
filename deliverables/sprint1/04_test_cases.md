# Sprint 1 Test Cases

## Automated Test Cases

| Test Case ID | Requirement | Scenario | Expected Result | Source |
| --- | --- | --- | --- | --- |
| TC-001 | US-1 | User submits valid registration details | Account is created and user is redirected to listings page | `accounts/tests.py` |
| TC-002 | US-3 | User submits valid email, OTP, and new password | Password is reset and user is redirected to login page | `accounts/tests.py` |
| TC-003 | US-5 | User opens listings page | Listings page loads successfully with HTTP 200 | `listings/tests.py` |
| TC-004 | US-4 | Logged-in user submits a valid new listing | Listing is created and linked to the authenticated tutor | `listings/tests.py` |

## Manual Demo Test Cases

| Test Case ID | Requirement | Scenario | Expected Result |
| --- | --- | --- | --- |
| MTC-001 | US-2 | User logs in with valid credentials | User is authenticated and redirected into the app |
| MTC-002 | US-2 | User logs out | User session ends and login page becomes available again |
| MTC-003 | US-3 | User edits profile info | Updated profile data appears on profile page |
| MTC-004 | US-4 | User edits an existing listing | Updated listing data is saved and visible on detail page |
| MTC-005 | US-4 | User deletes a listing | Listing is removed from the listing feed |
| MTC-006 | US-5 | User filters listings by category | Only matching listings appear |

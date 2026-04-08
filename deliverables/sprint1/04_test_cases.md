# Sprint 1 Test Cases

## Test Scope

The following test cases were prepared to verify the Sprint 1 scope:

- user registration
- user authentication
- profile management and password recovery
- listing creation and listing visibility
- basic listing management behavior

## Traceability to Sprint Requirements

| Requirement / User Story | Covered By |
| --- | --- |
| US-1 User Registration | TC-001 |
| US-2 User Login / Logout | MTC-001, MTC-002 |
| US-3 Profile Management and OTP Reset | TC-002, MTC-003 |
| US-4 Create / Manage Listings | TC-004, MTC-004, MTC-005 |
| US-5 View Listings | TC-003, MTC-006 |

## Automated Test Cases

| Test Case ID | Type | Related Requirement | Precondition | Test Steps | Expected Result | Source |
| --- | --- | --- | --- | --- | --- | --- |
| TC-001 | Automated | US-1 | System is running and registration route is available | Submit valid registration form data | User account is created and user is redirected to the listings page | `accounts/tests.py` |
| TC-002 | Automated | US-3 | Existing user has requested or been assigned a valid OTP | Submit valid email, OTP, and matching new password | Password is updated and user is redirected to login page | `accounts/tests.py` |
| TC-003 | Automated | US-5 | Listings page route is available | Open listings page | Page loads successfully with HTTP 200 response | `listings/tests.py` |
| TC-004 | Automated | US-4 | Authenticated user session exists | Submit valid listing creation form data | Listing is stored and linked to the authenticated tutor | `listings/tests.py` |

## Manual Test Cases

| Test Case ID | Type | Related Requirement | Precondition | Test Steps | Expected Result |
| --- | --- | --- | --- | --- | --- |
| MTC-001 | Manual | US-2 | Registered user exists | Open login page, enter valid credentials, submit form | User is authenticated and redirected into the application |
| MTC-002 | Manual | US-2 | User is logged in | Click logout action | User session ends and protected actions require login again |
| MTC-003 | Manual | US-3 | Logged-in user exists | Open profile edit page, change profile data, save | Updated profile information appears on profile page |
| MTC-004 | Manual | US-4 | Logged-in tutor owns an existing listing | Open listing edit page, change listing fields, save | Listing updates are persisted and displayed correctly |
| MTC-005 | Manual | US-4 | Logged-in tutor owns an existing listing | Open delete page and confirm deletion | Listing is removed from the system and no longer appears in the feed |
| MTC-006 | Manual | US-5 | At least one listing exists in the system | Open listings page and apply search/category filter | Matching listings are shown and non-matching listings are excluded |

## Test Design Notes

- Automated tests were implemented for core Sprint 1 backend behavior
- Manual test cases were retained for UI and demo-oriented validation
- Test case coverage is aligned with the sprint backlog and implemented features

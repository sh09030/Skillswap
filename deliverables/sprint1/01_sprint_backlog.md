# Sprint 1 Backlog

## Sprint Goal

Build the base system with authentication and listings so users can register and create/view skills.

## User Stories

| ID | User Story | Priority | Status |
| --- | --- | --- | --- |
| US-1 | As a student, I want to register an account so I can use SkillSwap. | High | Done |
| US-2 | As a user, I want to log in and log out securely so I can access my account. | High | Done |
| US-3 | As a user, I want to manage my profile and reset my password using OTP so I can recover account access. | High | Done |
| US-4 | As a tutor, I want to create, edit, and delete skill listings so I can offer my skills. | High | Done |
| US-5 | As a learner, I want to view available listings so I can find tutors. | High | Done |

## Sprint Tasks

### Authentication

- Set up Django project
- Configure database settings with MySQL-ready support and SQLite local fallback
- Implement custom user model
- Create registration form
- Create login/logout system
- Enable Django password hashing
- Implement OTP-based forgot password flow

### Listings

- Create listing model
- Build create, edit, delete, and detail views
- Connect listings to database
- Add search and category filtering on listing page

### Frontend

- Build shared layout and navigation
- Create registration, login, profile, and password reset pages
- Create listing UI pages

## Sprint Deliverables

- Users can register and log in
- Users can edit profile details
- Users can reset password with OTP in the Sprint 1 development flow
- Users can create and view listings
- Database schema is working
- Basic UI is functional

# Working Software Demo

## Run the Application

```bash
source .venv/bin/activate
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:

http://127.0.0.1:8000/

## Demo Flow

1. Open the homepage and show the listings feed.
2. Register a new user account from `/accounts/register/`.
3. Log in with the created account.
4. Open the profile page and show profile details.
5. Edit the profile and save changes.
6. Create a new skill listing.
7. Return to the listings page and show the new listing in the feed.
8. Open the listing detail page and show edit/delete access for the owner.
9. Show forgot password flow from `/accounts/forgot-password/`.
10. Use the OTP displayed in the system message and reset the password.
11. Log in again with the new password.
12. Open `/admin/` with the superuser and show admin-level management.

## Sprint 1 Implemented Features

- Registration
- Login/logout
- Profile view and edit
- OTP-based password reset for development demo
- Listing create/view/edit/delete
- Listing search and category filtering
- Admin support through Django admin

## Demo Note

Sprint 1 was verified locally with SQLite. The settings are prepared for MySQL, but a MySQL server/client was not available in the workspace during local execution.

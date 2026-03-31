from django.test import TestCase
from django.urls import reverse

from .models import User


class AuthenticationFlowTests(TestCase):
    def test_user_can_register(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "faraz",
                "email": "faraz@example.com",
                "first_name": "Faraz",
                "last_name": "Ali",
                "bio": "Backend student",
                "listed_skills": "Python, SQL",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )

        self.assertRedirects(response, reverse("listing_list"))
        self.assertTrue(User.objects.filter(username="faraz").exists())

    def test_password_reset_with_otp(self):
        user = User.objects.create_user(
            username="user1",
            email="user1@example.com",
            password="OldPass123!",
        )
        otp = user.create_reset_otp()

        response = self.client.post(
            reverse("password_reset_verify"),
            {
                "email": user.email,
                "otp": otp,
                "new_password1": "NewPass123!",
                "new_password2": "NewPass123!",
            },
        )

        self.assertRedirects(response, reverse("login"))
        user.refresh_from_db()
        self.assertTrue(user.check_password("NewPass123!"))

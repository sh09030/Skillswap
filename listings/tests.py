from django.test import TestCase
from django.urls import reverse

from accounts.models import User

from .models import Listing


class ListingTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="mentor",
            email="mentor@example.com",
            password="StrongPass123!",
        )

    def test_listing_page_loads(self):
        response = self.client.get(reverse("listing_list"))
        self.assertEqual(response.status_code, 200)

    def test_authenticated_user_can_create_listing(self):
        self.client.login(username="mentor", password="StrongPass123!")
        response = self.client.post(
            reverse("listing_create"),
            {
                "title": "Python Fundamentals",
                "category": "programming",
                "description": "Learn loops, functions, and debugging.",
                "availability": "Weekdays after 6 PM",
            },
        )

        listing = Listing.objects.get(title="Python Fundamentals")
        self.assertRedirects(response, reverse("listing_detail", args=[listing.pk]))
        self.assertEqual(listing.tutor, self.user)

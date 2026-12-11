from django.test import TestCase
from django.urls import reverse


class RestaurantWebsiteTests(TestCase):
    """Verify all four Spice & Ember pages and experiment requirements."""

    def test_home_page(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Spice &amp; Ember")
        self.assertContains(response, "Our New Menu")
        self.assertContains(response, "Book a Table")
        self.assertContains(response, "Opening Hours")
        self.assertContains(response, "S Vishwaraghav")

    def test_menu_page_has_twelve_items(self):
        response = self.client.get(reverse("menu"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "12 Signature Dishes")
        self.assertContains(response, "Ghee Roast Masala Dosa")
        self.assertContains(response, "Alphonso Mango Lassi")

    def test_administration_page_has_six_members(self):
        response = self.client.get(reverse("administration"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Founder &amp; Managing Director")
        self.assertContains(response, "Hospitality &amp; Operations Lead")

    def test_contact_page(self):
        response = self.client.get(reverse("contact"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "reservations@spiceandember.in")
        self.assertContains(response, "+91 44 2628 4510")
        post_response = self.client.post(
            reverse("contact"),
            {
                "name": "Karthik",
                "email": "karthik@example.com",
                "phone": "+91 98400 11223",
                "message": "Table for 4 at 7:30 PM",
            },
        )
        self.assertEqual(post_response.status_code, 200)
        self.assertContains(post_response, "Thank you, Karthik!")

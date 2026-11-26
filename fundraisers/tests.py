from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from .models import Fundraiser, Payment, Pledge


class ManageViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="organiser", password="test-password-123"
        )
        self.manage_url = reverse("manage")
        self.create_url = reverse("fundraiser_create")

    def test_manage_requires_login(self):
        response = self.client.get(self.manage_url)

        self.assertRedirects(
            response, f"{reverse('login')}?next={self.manage_url}"
        )

    def test_fundraiser_create_requires_login(self):
        response = self.client.get(self.create_url)

        self.assertRedirects(
            response, f"{reverse('login')}?next={self.create_url}"
        )

    def test_fundraiser_create_creates_fundraiser(self):
        self.client.force_login(self.user)

        response = self.client.post(
            self.create_url,
            {"name": "Community garden", "description": "Seeds", "target": 50000},
        )

        self.assertRedirects(response, self.manage_url)
        self.assertTrue(
            Fundraiser.objects.filter(name="Community garden", target=50000).exists()
        )


class PaymentCallbackTests(TestCase):
    def setUp(self):
        self.fundraiser = Fundraiser.objects.create(
            name="Test fundraiser", target=10000
        )
        self.pledge = Pledge.objects.create(
            fundraiser=self.fundraiser,
            name="Test donor",
            phone="0712345678",
            amount=2500,
        )
        self.callback_url = reverse(
            "payment_callback", args=[self.pledge.id]
        )

    def test_post_records_payment_and_shows_success_page(self):
        response = self.client.post(self.callback_url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "fundraisers/payment_success.html")
        payment = Payment.objects.get(pledge=self.pledge)
        self.assertEqual(payment.amount, self.pledge.amount)
        self.assertEqual(self.pledge.balance(), 0)

    def test_get_is_not_allowed(self):
        response = self.client.get(self.callback_url)

        self.assertEqual(response.status_code, 405)
        self.assertFalse(Payment.objects.filter(pledge=self.pledge).exists())

    def test_paid_pledge_does_not_create_another_payment(self):
        Payment.objects.create(
            pledge=self.pledge, amount=2500, reference="EXISTING-REF"
        )

        response = self.client.post(self.callback_url)

        self.assertRedirects(
            response, reverse("fundraiser_detail", args=[self.fundraiser.id])
        )
        self.assertEqual(Payment.objects.filter(pledge=self.pledge).count(), 1)

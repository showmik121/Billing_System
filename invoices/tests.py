from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Invoice


class DashboardViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='tester',
            password='secret123',
        )

    def test_dashboard_renders_for_authenticated_user(self):
        Invoice.objects.create(
            invoice_number='INV-001',
            customer_name='Alice Brown',
            amount='120.00',
            is_paid=True,
        )

        self.client.force_login(self.user)
        response = self.client.get(reverse('dashboard'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Dashboard')

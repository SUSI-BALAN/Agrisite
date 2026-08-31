from django.test import TestCase
from django.urls import reverse

from .models import Contact


class PageTests(TestCase):
    def test_public_pages_render(self):
        for route in ('home', 'about', 'services', 'contact'):
            with self.subTest(route=route):
                response = self.client.get(reverse(route))
                self.assertEqual(response.status_code, 200)

    def test_contact_submission_is_saved(self):
        response = self.client.post(
            reverse('contact'),
            {
                'name': 'Asha Kumar',
                'email': 'asha@example.com',
                'subject': 'Irrigation planning',
                'message': 'I would like help planning a drip irrigation system.',
            },
            follow=True,
        )
        self.assertRedirects(response, reverse('contact'))
        self.assertContains(response, 'Your message has been received')
        self.assertEqual(Contact.objects.count(), 1)

    def test_invalid_contact_submission_shows_errors(self):
        response = self.client.post(
            reverse('contact'),
            {'name': '', 'email': 'invalid', 'subject': '', 'message': 'short'},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please provide at least 10 characters')
        self.assertEqual(Contact.objects.count(), 0)

# Create your tests here.

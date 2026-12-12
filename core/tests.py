from datetime import timedelta
from unittest.mock import patch

from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .models import Product, Project


class ShowcaseTests(TestCase):
    def test_products_show_categories_until_products_are_published(self):
        url = reverse('products')
        product = Product.objects.create(
            title='Office workstation',
            category='Computing',
            description='Desktop for office applications.',
        )
        response = self.client.get(url)
        self.assertContains(response, 'Networking &amp; Wi-Fi')
        self.assertNotContains(response, product.title)

        product.is_published = True
        product.save(update_fields=['is_published'])
        response = self.client.get(url)
        self.assertContains(response, product.title)
        self.assertContains(response, 'href="/products/" aria-current="page"')

    def test_projects_only_show_published_completed_work(self):
        url = reverse('projects')
        self.assertContains(self.client.get(url), 'Project write-ups will appear here once published.')
        home_url = reverse('home')
        self.assertContains(self.client.get(home_url), 'Project write-ups will appear here once published.')

        today = timezone.localdate()
        for title, completed_on, is_published in (
            ('Office network installation', today, True),
            ('Draft storage upgrade', today, False),
            ('Scheduled Wi-Fi installation', today + timedelta(days=1), True),
        ):
            Project.objects.create(
                title=title,
                category='Infrastructure',
                description='Project description',
                completed_on=completed_on,
                is_published=is_published,
            )

        response = self.client.get(url)
        self.assertContains(response, 'Office network installation')
        self.assertNotContains(response, 'Draft storage upgrade')
        self.assertNotContains(response, 'Scheduled Wi-Fi installation')
        self.assertContains(response, 'href="/projects/" aria-current="page"')

        response = self.client.get(home_url)
        self.assertContains(response, '<h3>Office network installation</h3>', html=True)
        self.assertNotContains(response, 'Draft storage upgrade')
        self.assertNotContains(response, 'Scheduled Wi-Fi installation')

    def test_public_content_and_about_links(self):
        Project.objects.create(
            title='Sample: Office network upgrade', completed_on=timezone.localdate(),
            is_published=True,
        )
        for route in ('home', 'products', 'projects'):
            response = self.client.get(reverse(route))
            self.assertContains(response, 'href="/#company"', count=2)
            self.assertNotContains(response, 'Sample:')
            if route != 'products':
                self.assertContains(response, 'Project write-ups will appear here once published.')
            if route == 'home':
                self.assertContains(response, 'id="company"', count=1)
                self.assertNotContains(response, 'Freelance Opportunities')


@override_settings(CONTACT_RECIPIENT_EMAIL='quotes@example.invalid')
class QuoteTests(TestCase):
    data = {'name': 'Test', 'email': 'test@example.invalid', 'message': 'Check form'}

    def test_delivery(self):
        response = self.client.post(reverse('home'), self.data)
        self.assertContains(response, 'Enquiry received')
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ['quotes@example.invalid'])
        self.assertIn(self.data['message'], mail.outbox[0].body)

    def test_invalid_email(self):
        response = self.client.post(reverse('home'), {**self.data, 'email': 'invalid'})
        self.assertContains(response, 'Enter a valid email address.')
        self.assertEqual(mail.outbox, [])

    def test_delivery_failure_preserves_input(self):
        with self.assertLogs('core.views', level='ERROR'), patch('core.views.send_mail', side_effect=OSError):
            response = self.client.post(reverse('home'), self.data)
        self.assertContains(response, 'role="alert"')
        self.assertContains(response, self.data['message'])
        self.assertNotContains(response, 'Enquiry received')

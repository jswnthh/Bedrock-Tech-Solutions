from datetime import timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from django.conf import settings
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .checks import check_enquiry_mail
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

    @override_settings(DEBUG=True)
    def test_sample_projects_in_development(self):
        for title, published, days in [
            ('Sample: Office network', True, 0),
            ('Sample: Draft', False, 0),
            ('Sample: Scheduled', True, 1),
        ]:
            Project.objects.create(
                title=title, is_published=published,
                completed_on=timezone.localdate() + timedelta(days=days),
            )
        for route in ('home', 'projects'):
            response = self.client.get(reverse(route))
            self.assertContains(response, 'Sample: Office network')
            self.assertNotContains(response, 'Sample: Draft')
            self.assertNotContains(response, 'Sample: Scheduled')

    @override_settings(DEBUG=False)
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


@override_settings(
    EMAIL_BACKEND='django.core.mail.backends.smtp.EmailBackend',
    EMAIL_HOST='smtp.example.invalid',
    EMAIL_PORT=587,
    EMAIL_USE_TLS=True,
    EMAIL_USE_SSL=False,
    EMAIL_HOST_USER='',
    EMAIL_HOST_PASSWORD='',
    DEFAULT_FROM_EMAIL='web@example.invalid',
    CONTACT_RECIPIENT_EMAIL='quotes@example.invalid',
)
class QuoteTests(TestCase):
    data = {'name': 'Test', 'email': 'test@example.invalid', 'message': 'Check form'}

    @patch('django.core.mail.backends.smtp.EmailBackend.send_messages', return_value=1)
    def test_delivery(self, send):
        self.assertEqual(check_enquiry_mail(), [])
        response = self.client.post(reverse('home'), self.data)
        self.assertContains(response, 'Enquiry received')
        send.assert_called_once()
        message, = send.call_args.args[0]
        self.assertEqual(message.to, ['quotes@example.invalid'])
        self.assertEqual(message.from_email, 'web@example.invalid')
        self.assertIn(self.data['message'], message.body)

    @patch('core.views.send_mail')
    def test_invalid_configuration_never_sends(self, send):
        cases = [
            {'EMAIL_BACKEND': f'django.core.mail.backends.{backend}.EmailBackend'}
            for backend in ('console', 'dummy', 'locmem', 'filebased')
        ] + [
            {'CONTACT_RECIPIENT_EMAIL': ''},
            {'CONTACT_RECIPIENT_EMAIL': 'invalid'},
            {'DEFAULT_FROM_EMAIL': ''},
            {'EMAIL_HOST': ''},
            {'EMAIL_PORT': 0},
            {'EMAIL_USE_SSL': True},
            {'EMAIL_HOST_USER': 'incomplete'},
        ]
        for config in cases:
            with self.subTest(config=config), self.settings(**config):
                self.assertTrue(check_enquiry_mail())
                response = self.client.post(reverse('home'), self.data)
                self.assertContains(response, 'role="alert"')
                self.assertNotContains(response, 'Enquiry received')
                self.assertContains(response, self.data['message'])
        send.assert_not_called()

    @patch('core.views.send_mail', return_value=0)
    def test_zero_deliveries(self, send):
        response = self.client.post(reverse('home'), self.data)
        send.assert_called_once()
        self.assertContains(response, 'role="alert"')
        self.assertNotContains(response, 'Enquiry received')

    @patch('core.views.send_mail')
    def test_invalid_email(self, send):
        response = self.client.post(reverse('home'), {**self.data, 'email': 'invalid'})
        self.assertContains(response, 'Enter a valid email address.')
        send.assert_not_called()

    def test_delivery_failure_preserves_input(self):
        with self.assertLogs('core.views', level='ERROR'), patch('core.views.send_mail', side_effect=OSError):
            response = self.client.post(reverse('home'), self.data)
        self.assertContains(response, 'role="alert"')
        self.assertContains(response, self.data['message'])
        self.assertNotContains(response, 'Enquiry received')


class StaticCollectionTests(TestCase):
    def test_collect_public_and_admin_assets(self):
        self.assertEqual(settings.STATIC_ROOT, settings.BASE_DIR / 'staticfiles')
        with TemporaryDirectory() as root, self.settings(STATIC_ROOT=root, DEBUG=False):
            call_command('collectstatic', interactive=False, verbosity=0)
            for asset in ('css/style.css', 'js/main.js', 'images/Vintage Mesa Sun Poster.png',
                          'admin/css/base.css'):
                with self.subTest(asset=asset):
                    self.assertGreater((Path(root) / asset).stat().st_size, 0)

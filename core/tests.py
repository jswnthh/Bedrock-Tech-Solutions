from datetime import timedelta
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from PIL import Image

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .checks import check_enquiry_mail
from .models import Product, Project, Testimonial


class ShowcaseImageTests(TestCase):
    def setUp(self):
        self.client.force_login(get_user_model().objects.create_superuser(username='editor'))

    def test_admin_uploads_render_on_public_pages(self):
        buffer = BytesIO()
        Image.new('RGB', (4, 4)).save(buffer, format='PNG')
        with TemporaryDirectory() as root, self.settings(MEDIA_ROOT=root):
            for model, routes in [(Product, ['products']), (Project, ['projects', 'home'])]:
                url = reverse(f'admin:core_{model._meta.model_name}_add')
                form = self.client.get(url)
                self.assertContains(form, 'type="file"')
                self.assertNotContains(form, 'name="image_url"')
                data = {
                    'title': 'Upload test', 'description': 'Test description',
                    'category': 'Test', 'is_published': 'on',
                    'image': SimpleUploadedFile('test.png', buffer.getvalue(), 'image/png'),
                    'image_alt': 'Test image',
                }
                if model is Project:
                    data['completed_on'] = timezone.localdate().isoformat()
                self.assertEqual(self.client.post(url, data).status_code, 302)
                entry = model.objects.get()
                self.assertTrue(entry.image.storage.exists(entry.image.name))
                for route in routes:
                    self.assertContains(self.client.get(reverse(route)),
                                        f'src="{entry.image.url}" alt="Test image"')

    def test_invalid_upload_is_rejected(self):
        response = self.client.post(reverse('admin:core_product_add'), {
            'image': SimpleUploadedFile('test.png', b'invalid', 'image/png'),
        })
        self.assertIn('image', response.context['adminform'].form.errors)
        self.assertFalse(Product.objects.exists())

    def test_existing_link_is_used_until_upload(self):
        product = Product(image_url='https://example.org/original.jpg')
        self.assertEqual(product.image_src, product.image_url)
        product.image = 'showcase/updated.jpg'
        self.assertEqual(product.image_src, product.image.url)

    @override_settings(DEBUG=False)
    def test_missing_upload_uses_exact_bundled_photo_on_public_pages(self):
        name = 'showcase/2026/12/denny-bu-Jth4utoCVNo-unsplash.jpg'
        with TemporaryDirectory() as root, self.settings(MEDIA_ROOT=root):
            project = Project.objects.create(
                title='Network installation', image=name, is_published=True,
                completed_on=timezone.localdate(),
            )
            for route in ('home', 'projects'):
                response = self.client.get(reverse(route))
                self.assertContains(response, f'src="/static/images/{name}"')
                self.assertNotContains(response, project.image.url)

            project.image.storage.save(name, SimpleUploadedFile('photo.jpg', b'local'))
            self.assertEqual(project.image_src, project.image.url)

    def test_remote_storage_needs_no_existence_check(self):
        product = Product(image='showcase/remote.jpg')
        with patch.object(product.image, 'storage') as storage:
            storage.url.return_value = 'https://uploads.example.org/remote.jpg'
            self.assertEqual(product.image_src, storage.url.return_value)
            storage.exists.assert_not_called()


class ShowcaseTests(TestCase):
    @override_settings(DEBUG=True)
    def test_bento_loads_preview_early_and_archive_keeps_original(self):
        project = Project.objects.create(
            title='Sample: Office network upgrade', is_published=True,
            completed_on=timezone.localdate(),
            image='showcase/2026/12/denny-bu-Jth4utoCVNo-unsplash.jpg',
        )
        preview = '/static/images/showcase/2026/12/denny-bu-Jth4utoCVNo-unsplash.webp'
        home = self.client.get(reverse('home'))
        self.assertContains(home, f'srcset="{preview} 1x"')
        self.assertContains(home, 'loading="eager" fetchpriority="low"')
        archive = self.client.get(reverse('projects'))
        self.assertContains(archive, 'loading="lazy"')
        self.assertNotContains(archive, preview)
        project.title = 'Network installation'
        self.assertEqual(project.card_preview, '')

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
            for asset in ('css/style.css', 'js/main.js', 'images/valley.webp',
                          'images/mesa_masscots.webp', 'images/blob_Services.webp',
                          'images/bedrock.svg', 'images/scroll-cursor.svg',
                          'js/about.js', 'vendor/hairline/relay.js', 'vendor/hairline/LICENSE',
                          'admin/css/base.css'):
                with self.subTest(asset=asset):
                    self.assertGreater((Path(root) / asset).stat().st_size, 0)


class HomepageLayoutTests(TestCase):
    def test_projects_lead_directly_to_enquiry_cta(self):
        for debug in (True, False):
            with self.subTest(debug=debug), self.settings(DEBUG=debug):
                response = self.client.get(reverse('home'))
                self.assertContains(response, 'id="projects"')
                after_projects = response.content.decode().split('id="projects"', 1)[1].split('</section>', 1)[1]
                self.assertTrue(after_projects.lstrip().startswith('<section class="project-cta"'))
                self.assertContains(response, 'href="#contact">Discuss your project</a>')
                self.assertContains(response, 'id="contact"')


class MediaDeliveryTests(TestCase):
    @override_settings(DEBUG=False)
    def test_disk_delivery_is_limited_to_published_images(self):
        from django.http import Http404
        from django.test import RequestFactory
        from .media import serve_upload

        with TemporaryDirectory() as root, self.settings(MEDIA_ROOT=root):
            request = RequestFactory().get('/')
            entry = Product.objects.create(image=SimpleUploadedFile('photo.jpg', b'example'))
            name = entry.image.name
            for invalid in (name, '../photo.jpg', 'showcase/example.html', 'private/photo.jpg'):
                with self.assertRaises(Http404):
                    serve_upload(request, invalid)
            entry.is_published = True
            entry.save()
            response = serve_upload(request, name)
            self.addCleanup(response.close)
            self.assertEqual(response['Content-Type'], 'image/jpeg')
            self.assertEqual(b''.join(response.streaming_content), b'example')


class ProjectSpreadTests(TestCase):
    @override_settings(DEBUG=False)
    def test_public_spread_uses_only_reviewed_feedback(self):
        Testimonial.objects.create(quote='Draft', attribution='Private')
        for quote, attribution in [
            ('Older entry', 'Older author'), ('Entry one', 'Author one'),
            ('Entry two', 'Author two'), ('Demo: example', 'Preview'),
            ('Internal', ' Test: author'),
        ]:
            Testimonial.objects.create(quote=quote, attribution=attribution, is_published=True)
        response = self.client.get(reverse('home'))
        self.assertContains(response, '<blockquote>', count=2)
        self.assertContains(response, 'Entry two')
        self.assertContains(response, 'Author one')
        for text in ('Draft', 'Older entry', 'Demo: example', 'Internal'):
            self.assertNotContains(response, text)
        self.assertNotContains(response, 'Project write-ups will appear here')

    def test_projects_and_quotes_are_independent(self):
        for i in range(4):
            Project.objects.create(title=f'Project {i}', completed_on=timezone.localdate(),
                                   is_published=True)
        entry = Testimonial.objects.create(quote='<em>Preview</em>', attribution='Editor')
        response = self.client.get(reverse('home'))
        self.assertNotContains(response, 'client voices')
        self.assertNotContains(response, '<blockquote>')
        entry.is_published = True
        entry.save()
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'client voices')
        self.assertContains(response, '<blockquote>&lt;em&gt;Preview&lt;/em&gt;</blockquote>')
        self.assertContains(response, 'class="project-entry"', count=3)
        self.assertNotContains(response, 'Project 3')
        self.assertNotContains(self.client.get(reverse('projects')), '<blockquote>')

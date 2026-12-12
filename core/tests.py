from datetime import timedelta

from django.test import TestCase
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

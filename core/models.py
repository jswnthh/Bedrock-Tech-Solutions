from django.contrib.staticfiles import finders
from django.core.files.storage import FileSystemStorage
from django.db import models
from django.templatetags.static import static


class ShowcaseEntry(models.Model):
    title = models.CharField(max_length=160)
    category = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='showcase/%Y/%m/', blank=True)
    # Preserve existing remote images until an upload replaces them.
    image_url = models.URLField(blank=True, max_length=500)
    image_alt = models.CharField(blank=True, max_length=200)
    is_published = models.BooleanField(default=False)

    class Meta:
        abstract = True

    @property
    def image_src(self):
        if self.image:
            # A deployment may include the bundled photo but not the local
            # upload directory. Never probe remote storage during rendering.
            storage = self.image.storage
            if isinstance(storage, FileSystemStorage) and not storage.exists(self.image.name):
                bundled = f'images/{self.image.name}'
                if finders.find(bundled):
                    return static(bundled)
            return self.image.url
        return self.image_url


class Product(ShowcaseEntry):
    class Meta:
        ordering = ('category', 'title', 'pk')


class Project(ShowcaseEntry):
    completed_on = models.DateField()

    @property
    def card_preview(self):
        """Smaller derivatives of the bundled sample photographs only."""
        if self.image and self.title.startswith('Sample: ') and self.image.name.endswith('.jpg'):
            preview = 'images/' + self.image.name.removesuffix('.jpg') + '.webp'
            if finders.find(preview):
                return static(preview)
        return ''

    class Meta:
        ordering = ('-completed_on', 'title', 'pk')

    def __str__(self):
        return self.title


class Testimonial(models.Model):
    attribution = models.CharField(max_length=160)
    quote = models.TextField()
    is_published = models.BooleanField(
        default=False, help_text="Publish only client-approved wording and attribution.",
    )

    class Meta:
        ordering = ('-pk',)

    def __str__(self):
        return self.attribution

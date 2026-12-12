from django.db import models

class ShowcaseEntry(models.Model):
    title = models.CharField(max_length=160)
    category = models.CharField(max_length=100)
    description = models.TextField()
    image_url = models.URLField(blank=True, max_length=500)
    image_alt = models.CharField(blank=True, max_length=200)
    is_published = models.BooleanField(default=False)

    class Meta:
        abstract = True

    def __str__(self):
        return self.title


class Product(ShowcaseEntry):
    class Meta:
        ordering = ('category', 'title', 'pk')


class Project(ShowcaseEntry):
    completed_on = models.DateField()

    class Meta:
        ordering = ('-completed_on', 'title', 'pk')

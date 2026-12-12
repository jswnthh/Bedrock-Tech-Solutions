from django.contrib import admin

from .models import Product, Project, Testimonial


class ShowcaseAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_published')
    exclude = ('image_url',)
    list_filter = ('is_published', 'category')
    search_fields = ('title', 'category', 'description')


admin.site.register(Product, ShowcaseAdmin)


@admin.register(Project)
class ProjectAdmin(ShowcaseAdmin):
    list_display = ('title', 'category', 'completed_on', 'is_published')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('attribution', 'is_published')
    list_filter = ('is_published',)
    search_fields = ('attribution', 'quote')

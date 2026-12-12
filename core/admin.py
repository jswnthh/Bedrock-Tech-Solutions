from django.contrib import admin

from .models import Product, Project


class ShowcaseAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_published')
    list_filter = ('is_published', 'category')
    search_fields = ('title', 'category', 'description')


admin.site.register(Product, ShowcaseAdmin)


@admin.register(Project)
class ProjectAdmin(ShowcaseAdmin):
    list_display = ('title', 'category', 'completed_on', 'is_published')

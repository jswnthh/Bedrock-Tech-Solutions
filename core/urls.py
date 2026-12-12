from django.urls import path
from .views import home, products, projects

urlpatterns = [
    path('', home, name='home'),
    path('products/', products, name='products'),
    path('projects/', projects, name='projects'),
]

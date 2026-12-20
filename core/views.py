import logging
from smtplib import SMTPException

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.shortcuts import render
from django.utils import timezone

from .checks import check_enquiry_mail
from .models import Product, Project, Testimonial


logger = logging.getLogger(__name__)
SERVICES = (
    'Network infrastructure',
    'Server & workstation setup',
    'Security & CCTV',
    'Backup & support',
    'Other / unsure',
)

PRODUCT_CATEGORIES = (
    {
        'category': 'Computing',
        'title': 'PCs & workstations',
        'description': 'Custom desktop systems for office software and specialist workloads.',
    },
    {
        'category': 'Compute infrastructure',
        'title': 'Servers',
        'description': 'Hardware for business applications, shared resources, and centralized access.',
    },
    {
        'category': 'Connectivity',
        'title': 'Networking & Wi-Fi',
        'description': 'Routers, managed switches, firewalls, and wireless access points.',
    },
    {
        'category': 'Physical security',
        'title': 'CCTV equipment',
        'description': 'Network cameras and recording equipment for site monitoring.',
    },
    {
        'category': 'Data protection',
        'title': 'Storage & backup',
        'description': 'NAS and RAID equipment for shared storage and backup systems.',
    },
)


def products(request):
    published_products = Product.objects.filter(is_published=True)
    return render(request, 'products.html', {
        'products': published_products or PRODUCT_CATEGORIES,
    })


PREVIEW_PREFIX = r'^\s*(sample|test|dummy|demo)\s*:'


def published_projects():
    entries = Project.objects.filter(
        is_published=True, completed_on__lte=timezone.localdate(),
    )
    if settings.DEBUG:
        return entries
    return entries.exclude(title__iregex=PREVIEW_PREFIX)


def projects(request):
    return render(request, 'projects.html', {
        'projects': published_projects(),
    })


def published_testimonials():
    entries = Testimonial.objects.filter(is_published=True)
    if settings.DEBUG:
        return entries
    return (entries.filter(pk__in=settings.APPROVED_TESTIMONIAL_IDS)
            .exclude(attribution__iregex=PREVIEW_PREFIX).exclude(quote__iregex=PREVIEW_PREFIX))


def home(request):
    testimonials = list(published_testimonials())
    context = {
        'services': SERVICES,
        'projects': published_projects()[:3],
        'testimonials': testimonials,
        'testimonial_preview': settings.DEBUG and not testimonials,
    }

    if request.method == 'POST':
        enquiry = {
            field: request.POST.get(field, '').strip()
            for field in ('name', 'email', 'service', 'message')
        }
        context['enquiry'] = enquiry
        try:
            validate_email(enquiry['email'])
        except ValidationError:
            context['contact_error'] = 'Enter a valid email address.'

        if not enquiry['name']:
            context['contact_error'] = 'Enter your name.'
        elif enquiry['service'] and enquiry['service'] not in SERVICES:
            context['contact_error'] = 'Choose a service from the list.'

        if 'contact_error' not in context:
            delivered = 0
            if not check_enquiry_mail():
                try:
                    delivered = send_mail(
                        subject=f'Website enquiry: {enquiry["service"] or "General"}',
                        message=(
                            f'Name: {enquiry["name"]}\nEmail: {enquiry["email"]}\n'
                            f'Service: {enquiry["service"]}\n\n{enquiry["message"]}'
                        ),
                        from_email=None,
                        recipient_list=[settings.CONTACT_RECIPIENT_EMAIL],
                    )
                except (OSError, SMTPException):
                    logger.error('Unable to send website enquiry')

            if delivered == 1:
                context['sent'] = True
                del context['enquiry']
            else:
                context['contact_error'] = 'Your enquiry could not be sent. Please try again later.'

    return render(request, 'home.html', context)

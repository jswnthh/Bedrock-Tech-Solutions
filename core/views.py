import logging
from smtplib import SMTPException

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.shortcuts import render


logger = logging.getLogger(__name__)
SERVICES = (
    'Network infrastructure',
    'Server & workstation setup',
    'Security & CCTV',
    'Backup & support',
    'Other / unsure',
)


def home(request):
    context = {'services': SERVICES}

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
            if settings.CONTACT_RECIPIENT_EMAIL:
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
                    logger.exception('Unable to send website enquiry')

            if delivered:
                context['sent'] = True
                del context['enquiry']
            else:
                context['contact_error'] = 'Your enquiry could not be sent. Please try again later.'

    return render(request, 'home.html', context)

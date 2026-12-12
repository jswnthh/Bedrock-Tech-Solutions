from django.conf import settings
from django.core.checks import Error, register
from django.core.exceptions import ValidationError
from django.core.validators import validate_email


@register(deploy=True)
def check_enquiry_mail(app_configs=None, **kwargs):
    """Use the same SMTP readiness rules at deployment and before sending."""
    errors = []
    if settings.EMAIL_BACKEND != 'django.core.mail.backends.smtp.EmailBackend':
        errors.append(Error('Enquiries require the Django SMTP backend.', id='core.E001'))
    if not settings.EMAIL_HOST.strip() or not 1 <= settings.EMAIL_PORT <= 65535:
        errors.append(Error('Configure the SMTP host and port.', id='core.E002'))
    if settings.EMAIL_USE_TLS and settings.EMAIL_USE_SSL:
        errors.append(Error('Choose either STARTTLS or SSL, not both.', id='core.E003'))
    if bool(settings.EMAIL_HOST_USER) != bool(settings.EMAIL_HOST_PASSWORD):
        errors.append(Error('SMTP credentials must be configured together.', id='core.E004'))
    for name, code in [('DEFAULT_FROM_EMAIL', 'core.E005'), ('CONTACT_RECIPIENT_EMAIL', 'core.E006')]:
        try:
            validate_email(getattr(settings, name))
        except ValidationError:
            errors.append(Error(f'Configure a valid {name} address.', id=code))
    return errors

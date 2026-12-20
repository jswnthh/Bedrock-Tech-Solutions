# Bedrock Tech Solutions

This Django application serves the company website and admin. The tested runtime is CPython 3.14.4 on Linux. [requirements.txt](requirements.txt) pins Django and its runtime dependencies, including the Windows-only time zone package. Use a new virtual environment when updating the pins. Check release advisories and rerun the tests before accepting an update.

## Local setup

From the folder containing manage.py, use a POSIX shell with Python 3.14 available.

```sh
python3.14 -m venv venv
. venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
test -e .env || cp .env.example .env
```

Set a unique DJANGO_SECRET_KEY in the ignored local .env or inject it into the shell. For a temporary local key in this shell, use the following command.

```sh
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(64))')"
```

The existing environment takes precedence over .env. The example enables debug for local development only. Leave SMTP fields empty to work without sending mail. Enquiries will show the existing retry message and retain the input. Tests use isolated data and mocked delivery.

```sh
python manage.py check
python manage.py migrate
python manage.py test
python manage.py runserver 127.0.0.1:8000
```

Visit http://127.0.0.1:8000/. Use runserver only for development.

## Product and project images

In Django admin, choose an image file and enter descriptive alt text on a Product or Project. Pillow validates image uploads. Existing remote links remain a fallback when no upload is set. Clearing an upload restores the previous link if one exists.

Development uses `media/showcase/` and serves uploads under `/media/` when debug is enabled. In production, provide persistent writable storage for `MEDIA_ROOT`, back it up and serve `/media/` as non-executable public files separately from static assets. Uploaded files are public even if the entry is a draft. Only upload material intended for publication. Clearing or replacing an upload leaves the old file in storage.

### Production content and Render media

The homepage pairs up to three published projects with the two most recently added published testimonials. In Django admin, enter client-approved wording and attribution under Testimonials and select **Is published**. No project association is implied. With no published testimonials, the homepage shows projects alone.

Migration 0004 removes the former testimonial table. Export any approved feedback from older installations before migrating. Migration 0005 creates an empty text-only table.

Production excludes project titles, testimonial quotes and attributions starting with `Sample:`, `Test:`, `Dummy:` or `Demo:` from public display. See [P0 storage and visual review](docs/p0/README.md) for the optional Render disk setup.

## Release preparation

Use a stable secret supplied by the deployment environment, DJANGO_DEBUG=False and a comma-separated DJANGO_ALLOWED_HOSTS list of approved hostnames. Never put secrets in source files, example settings, build output or public static directories. Use a production WSGI or ASGI server compatible with the target environment. The application entry points are `bedrock.wsgi:application` and `bedrock.asgi:application`. Choose and provision the server separately. Review migrations and back up existing data before applying migrations.

### Enquiry delivery

- Set DJANGO_EMAIL_BACKEND to `django.core.mail.backends.smtp.EmailBackend`. Existing .env files that explicitly select console must be updated. Development-only and unverified backends cannot acknowledge enquiries.
- Set DJANGO_EMAIL_HOST and DJANGO_EMAIL_PORT to the relay hostname and integer port. Match its encryption mode. The default is STARTTLS on 587. For implicit TLS set DJANGO_EMAIL_USE_TLS=False and DJANGO_EMAIL_USE_SSL=True with the relay's port. Never enable both. Use encrypted transport for external SMTP.
- Supply DJANGO_EMAIL_HOST_USER and DJANGO_EMAIL_HOST_PASSWORD together when required. Leave both empty only for a relay that permits unauthenticated delivery.
- Set DJANGO_DEFAULT_FROM_EMAIL to an authorized sender and DJANGO_CONTACT_RECIPIENT_EMAIL to a single monitored mailbox. Use plain addresses without display names.
- Run `python manage.py check --deploy` with the actual release settings before routing traffic. Treat core.E001 through core.E006 as blockers. These checks validate configuration only. They do not connect to the relay. Review all other warnings separately.
- Submit a synthetic staging enquiry to an approved test mailbox. Verify receipt, sender, message contents and absence of personal data in logs. Confirm failure retains input. The success response means SMTP accepted one message. Later bounces require monitoring.

### Static assets

```sh
python manage.py collectstatic --dry-run --noinput
python manage.py collectstatic --noinput
```

Collect into a fresh build directory for each release. Django writes to `staticfiles/` beside manage.py, separate from source assets. Publish only that directory at `/static/` through the chosen web server or static hosting layer. Keep the source tree, database and .env private. Collection does not configure serving. If build and runtime use separate filesystems, explicitly transfer the collected directory with the matching release.

With debug off, check that the following paths return the expected file contents and MIME types on staging.

- `/static/css/style.css`
- `/static/js/main.js`
- `/static/images/Vintage%20Mesa%20Sun%20Poster.png`
- `/static/admin/css/base.css`

Open the public home and admin login pages and check the stylesheet, hero, navigation and console. See the [technical roadmap](docs/TECHNICAL_ROADMAP.md) for outstanding release checks.

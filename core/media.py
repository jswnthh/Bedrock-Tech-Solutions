"""Optional local disk delivery for a single-instance Render web service."""
from pathlib import PurePosixPath

from django.core.files.storage import default_storage
from django.http import FileResponse, Http404
from django.views.decorators.http import require_safe

from .models import Product
from .views import published_projects, published_testimonials

IMAGE_TYPES = {
    '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png',
    '.webp': 'image/webp', '.gif': 'image/gif', '.avif': 'image/avif',
}


@require_safe
def serve_upload(request, name):
    path = PurePosixPath(name)
    content_type = IMAGE_TYPES.get(path.suffix.lower())
    if not content_type or '..' in path.parts or path.is_absolute():
        raise Http404
    if name.startswith('testimonials/'):
        allowed = published_testimonials().filter(image=name).exists()
    elif name.startswith('showcase/'):
        allowed = (Product.objects.filter(is_published=True, image=name).exists()
                   or published_projects().filter(image=name).exists())
    else:
        allowed = False
    if not allowed:
        raise Http404
    try:
        stream = default_storage.open(name, 'rb')
    except FileNotFoundError as exc:
        raise Http404 from exc
    return FileResponse(stream, content_type=content_type, headers={
        'X-Content-Type-Options': 'nosniff', 'Cache-Control': 'no-cache',
    })

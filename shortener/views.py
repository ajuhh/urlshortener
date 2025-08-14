from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import URLMapping
from .forms import URLForm


def index(request):
    short_url = None
    if request.method == 'POST':
        form = URLForm(request.POST)
        if form.is_valid():
            url_mapping = form.save()
            host = request.get_host()
            short_url = f"http://{host}/{url_mapping.short_code}"
            # Redirect to list page with ?show=1 if you want to auto-show after submit
            # return redirect(f"/list/?show=1")
    else:
        form = URLForm()
    return render(request, 'shortener/index.html', {
        'form': form,
        'short_url': short_url,
        'now': timezone.now(),
    })


def go_url(request, short_code):
    mapping = get_object_or_404(URLMapping, short_code=short_code)
    return redirect(mapping.original_url)


def list_urls(request):
    urls = []
    if "show" in request.GET:
        urls = URLMapping.objects.all()
    return render(request, 'shortener/list_urls.html', {'urls': urls})

from django.contrib import admin
from django.urls import path, include, re_path
from wagtail.admin import urls as wagtailadmin_urls
from wagtail.documents import urls as wagtaildocs_urls
from .views import frontend  # views.py'deki frontend fonksiyonunu içe aktar

urlpatterns = [
    path('cms/', include(wagtailadmin_urls)),
    path('documents/', include(wagtaildocs_urls)),
    path('admin/', admin.site.urls),
    path("base/", include("base.urls")),
    path("events/", include("events.urls")),
    # path("locations/", include("locations.urls")),
    path("jobs/", include("jobs.urls")),
    re_path(r'^(?!static/).*$', frontend, name='frontend'),
]

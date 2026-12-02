from django.contrib import admin
from django.urls import include, path
from django.conf.urls.static import static
from django.conf import settings

from . import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("products/", include("products.urls")),
    path("users/", include("users.urls"))
]

urlpatterns += static (
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)
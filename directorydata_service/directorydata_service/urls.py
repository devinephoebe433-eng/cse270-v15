
"""
URL configuration for directorydata_service project.
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("users/", include("users.urls")),
    path("data/", include("data.urls")),
    path("admin/", admin.site.urls),
]

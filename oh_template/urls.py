"""oh_template URL Configuration"""
from django.contrib import admin
from django.urls import include, path, re_path

from main import oh_login

urlpatterns = [
    path('', include('main.urls')),
    path('admin/', admin.site.urls),
    # Ahead of the openhumans package's URLs, so its complete view runs only
    # after the OAuth state check.
    path('openhumans/login/', oh_login.login, name='login'),
    re_path(r'^openhumans/complete/?$', oh_login.complete),
    path('openhumans/', include('openhumans.urls')),
]

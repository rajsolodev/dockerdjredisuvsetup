
from django.contrib import admin
from django.urls import path
from core.views import fetch_posts

urlpatterns = [
    path('admin/', admin.site.urls),
    path("posts/", fetch_posts, name="fetch_posts"),
]

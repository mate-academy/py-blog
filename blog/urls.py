from django.urls import include, path

from .views import index

app_name = "blog"

urlpatterns = [
    path("", views.index, name="index"),
]

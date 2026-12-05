from django.urls import path

from .views import index

app_name = "blog"

urlpatterns = [
    path("", index, name="index"),
    path("posts/<int:pk>/", PostDetailView.as_view(), name="post-detail")
]

from django.urls import path
from blog.views import PostDetailView, index

app_name = "blog"

urlpatterns = [
    path("", index, name="index"),
    path("posts/<int:pk>/", PostDetailView.as_view(), name="post-detail"),
]

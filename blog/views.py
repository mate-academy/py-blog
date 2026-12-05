from django.shortcuts import render
from django.views.generic import DetailView

from .models import Post
from .forms import CommentaryForm


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"


def index(request):
    posts = Post.objects.order_by("-created_time")
    return render(request, "blog/index.html", {"posts": posts})

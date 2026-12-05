from django.shortcuts import render
from django.views.generic import DetailView

from .models import Post
from .forms import CommentaryForm


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = CommentaryForm(user=self.request.user)
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentaryForm(
            request.POST,
            user=request.user,
        )


def index(request):
    posts = Post.objects.order_by("-created_time")
    return render(request, "blog/index.html", {"posts": posts})

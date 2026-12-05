from django.shortcuts import render, redirect
from django.views.generic import DetailView

from .models import Post
from .forms import CommentaryForm


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        form = kwargs.get("form")
        if form is None:
            form = CommentaryForm(user=self.request.user)
            context["form"] = form
        else:
            context = self.get_context_data(form=form)
            return self.render_to_response(context)
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentaryForm(
            request.POST,
            user=request.user,
        )
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = self.object
            comment.user = request.user
            comment.save()
            return redirect("blog:post-detail", pk=self.object.pk)
        else:
            context = {
                "form": form,
                "context": self.get_context_data(**kwargs),
            }
            return self.render_to_response(context)


def index(request):
    posts = Post.objects.order_by("-created_time")
    return render(request, "blog/index.html", {"posts": posts})

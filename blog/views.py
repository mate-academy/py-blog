from django.db.models import Count
from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView

from blog.forms import CommentaryForm
from blog.models import Post


# Create your views here.
class PostListView(ListView):
    model = Post
    template_name = "blog/index.html"
    context_object_name = "post_list"
    paginate_by = 5
    queryset = (
        Post.objects.select_related("owner")
        .annotate(num_comments=Count("commentary"))
        .order_by("-created_time")
    )


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"
    context_object_name = "post"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["comments"] = (
            self
            .object
            .commentary
            .select_related("user")
            .all()
        )
        context.setdefault("form", CommentaryForm(user=self.request.user))
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentaryForm(request.POST, user=request.user)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = self.object
            comment.user = request.user
            comment.save()
            return redirect("blog:post-detail", pk=self.object.pk)

        return render(
            request,
            self.template_name,
            self.get_context_data(form=form),
        )

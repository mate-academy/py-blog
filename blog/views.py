from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView

from blog.forms import CommentaryForm
from blog.models import Post


# Create your views here.
class PostListView(ListView):
    model = Post
    template_name = "blog/index.html"
    context_object_name = "post_list"
    paginate_by = 5
    ordering = ["-created_time"]


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post-detail.html"
    context_object_name = "post"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["comments"] = self.object.commentary.all()
        context.setdefault("form", CommentaryForm())
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentaryForm(request.POST, user=request.user)

        if not request.user.is_authenticated:
            form.add_error(None, "You must login to leave comment.")
            return render(
                request,
                self.template_name,
                self.get_context_data(form=form),
                status=403,
            )

        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = self.object
            comment.user = request.user
            comment.save()
            return redirect("blog:post-detail", pk=self.object.pk)

        return render(
            request,
            self.template_name,
            self.get_context_data(form=form)
        )

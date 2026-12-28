from django.db.models import Count, Prefetch
from django.shortcuts import redirect
from django.views.generic import DetailView, ListView

from .forms import CommentaryForm
from .models import Commentary, Post


class PostListView(ListView):
    queryset = Post.objects.select_related("owner").annotate(
        comment_count=Count("comments")
    ).order_by("-created_time", "pk")
    paginate_by = 5


class PostDetailView(DetailView):
    queryset = Post.objects.select_related("owner").prefetch_related(
        Prefetch(
            "comments", queryset=Commentary.objects.select_related("user")
        )
    )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if "form" not in context:
            context["form"] = CommentaryForm(user=self.request.user)
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentaryForm(request.POST, user=request.user)
        if form.is_valid():
            form.instance.user = request.user
            form.instance.post = self.object
            form.save()
            return redirect(self.object)
        return self.render_to_response(self.get_context_data(form=form))

from django.views import generic
from django.db.models import Count

from blog.models import Post


class IndexView(generic.ListView):
    model = Post
    template_name = "blog/index.html"
    context_object_name = "posts"
    ordering = ["-created_time"]
    paginate_by = 5

    def get_queryset(self):
        return (
            Post.objects.select_related("owner")
            .annotate(comments_count=Count("commentaries"))
            .order_by("-created_time")
        )
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        session = self.request.session
        session["num_visits"] = session.get("num_visits", 0) + 1
        context["num_visits"] = session["num_visits"]
        return context


class PostDetailView(generic.DetailView):
    model = Post
    queryset = (
        Post.objects
        .select_related("owner")
        .prefetch_related("commentaries__user")
    )

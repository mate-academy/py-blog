from django.http import HttpRequest, HttpResponse
from django.views import generic
from django.db.models import Count
from django.urls import reverse
from django.shortcuts import render, redirect
from django.core.paginator import Paginator

from blog.models import Post
from blog.forms import CommentaryForm


def index(request: HttpRequest) -> HttpResponse:
    post_list = (
        Post.objects
        .select_related("owner")
        .annotate(comments_count=Count("commentaries"))
        .order_by("-created_time")
    )
    num_visits = request.session.get("num_visits", 0) + 1
    request.session["num_visits"] = num_visits

    paginator = Paginator(post_list, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "post_list": page_obj,
        "page_obj": page_obj,
        "num_visits": num_visits
    }
    return render(request, "blog/index.html", context=context)


class PostDetailView(generic.DetailView):
    model = Post
    queryset = (
        Post.objects
        .select_related("owner")
        .prefetch_related("commentaries__user")
    )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context.setdefault(
            "form",
            CommentaryForm(user=self.request.user)
        )

        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        form = CommentaryForm(
            request.POST,
            user=request.user
        )

        if form.is_valid():
            commentary = form.save(commit=False)
            commentary.user = request.user
            commentary.post = self.object
            commentary.save()

            return redirect(
                reverse(
                    "blog:post-detail",
                    kwargs={"pk": self.object.pk}
                )
            )

        context = self.get_context_data(form=form)

        return self.render_to_response(context)

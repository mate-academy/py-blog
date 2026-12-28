from django.test import TestCase

from .models import Commentary, Post, User


class CommentTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author = User.objects.create_user(username="author")
        cls.reader = User.objects.create_user(username="reader")
        cls.post = Post.objects.create(
            owner=cls.author, title="Example", content="Hello"
        )
        cls.url = cls.post.get_absolute_url()

    def test_guest_form_is_invalid(self):
        response = self.client.post(self.url, {"content": "Hello"})
        form = response.context["form"]
        self.assertFalse(form.is_valid())
        self.assertEqual(
            list(form.non_field_errors()), ["Sign in to leave a comment."]
        )
        self.assertFalse(Commentary.objects.exists())

    def test_blank_comment_is_rejected(self):
        self.client.force_login(self.reader)
        response = self.client.post(self.url, {"content": "  "})
        self.assertIn("content", response.context["form"].errors)
        self.assertFalse(Commentary.objects.exists())

    def test_comment_uses_logged_in_reader_and_current_post(self):
        self.client.force_login(self.reader)
        response = self.client.post(
            self.url,
            {"content": "Nice!", "user": self.author.pk, "post": 999},
            follow=True,
        )
        self.assertRedirects(response, self.url)
        self.assertContains(response, "Nice!")
        comment = Commentary.objects.get()
        self.assertEqual(comment.user, self.reader)
        self.assertEqual(comment.post, self.post)

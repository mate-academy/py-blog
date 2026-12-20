from django import forms
from django.core.exceptions import ValidationError

from blog.models import Commentary


class CommentaryForm(forms.ModelForm):

    def __init__(self, *args, user=None, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()

        if not self.user or not self.user.is_authenticated:
            raise ValidationError("You must be logged in to post a comment.")

        return cleaned_data

    class Meta:
        model = Commentary
        fields = ["content"]
        widgets = {
            "content": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Write your comment..."
            })
        }

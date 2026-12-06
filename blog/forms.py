from typing import Any

from django import forms
from django.contrib.auth.models import AbstractBaseUser
from django.core.exceptions import ValidationError

from blog.models import Commentary


class CommentaryForm(forms.ModelForm):
    def __init__(
        self,
        *args: Any,
        user: AbstractBaseUser | None = None,
        **kwargs: Any,
    ) -> None:
        self.user = user
        super().__init__(*args, **kwargs)

    def clean(self) -> dict[str, Any]:
        cleaned_data = super().clean()
        if self.user is None or not self.user.is_authenticated:
            raise ValidationError(
                "Only authenticated users can leave comments."
            )
        return cleaned_data

    class Meta:
        model = Commentary
        fields = ["content"]
        labels = {
            "content": "",
        }
        widgets = {
            "content": forms.Textarea(
                attrs={
                    "rows": 4,
                }
            ),
        }

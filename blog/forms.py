from django import forms
from .models import Commentary


class CommentaryForm(forms.ModelForm):
    def __init__(self, *args, user=None, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        if not self.user or not self.user.is_authenticated:
            raise forms.ValidationError("Увійди, щоб залишити коментар.")
        return cleaned_data

    class Meta:
        model = Commentary
        fields = ["content"]

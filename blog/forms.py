from django import forms

from blog.models import Commentary


class CommentaryForm(forms.ModelForm):
    def __init__(self, *args, user=None, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        if self.user is None or not self.user.is_authenticated:
            self.add_error(None, "You must login to leave comment.")
        return cleaned_data

    class Meta:
        model = Commentary
        fields = ["content"]

from django import forms

from core.mixins import StyledFormMixin
from pages.models import Page


class PageForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Page
        fields = "__all__"
        exclude = [
            "slug",
        ]

from django import forms

from core.mixins import StyledFormMixin
from news.models import News


class NewsForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = News
        fields = "__all__"
        exclude = [
            "category",
            "slug",
        ]

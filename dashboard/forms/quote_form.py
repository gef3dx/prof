from django import forms

from core.mixins import StyledFormMixin
from quotes.models import Quote


class QuoteForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Quote
        fields = ["text", "avatar", "author_name", "author_post", "order", "is_active"]
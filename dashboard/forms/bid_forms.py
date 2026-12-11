from django import forms

from bid.models import Appeal, JoinRequest
from core.mixins import StyledFormMixin


class AppealDashboardForm(StyledFormMixin, forms.ModelForm):
    """Форма обращения для Dashboard: профсоюз подставляется из залогиненного пользователя."""

    class Meta:
        model = Appeal
        exclude = ["user"]
        widgets = {
            "text_bid": forms.Textarea(attrs={"rows": 4}),
        }


class JoinDashboardForm(StyledFormMixin, forms.ModelForm):
    """Форма заявки на вступление для Dashboard: профсоюз подставляется из залогиненного пользователя."""

    class Meta:
        model = JoinRequest
        exclude = ["user"]

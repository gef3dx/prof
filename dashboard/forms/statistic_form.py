from django import forms

from core.mixins import StyledFormMixin
from stats.models import Statistic


class StatisticForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Statistic
        fields = ["number", "title", "description", "order", "is_active"]
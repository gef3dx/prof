from django import forms

from core.mixins import StyledFormMixin
from vacancies.models import Vacancy


class VacancyForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Vacancy
        fields = "__all__"
        exclude = ["profsoyuz"]
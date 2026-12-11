from django import forms

from core.mixins import StyledFormMixin
from slider.models import Slider


class SliderForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Slider
        fields = "__all__"

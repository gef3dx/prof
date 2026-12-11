from django import forms

from core.mixins import StyledFormMixin
from site_settings.models import SiteSettings


class SiteSettingsForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = "__all__"

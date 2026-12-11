from django.urls import reverse_lazy
from django.views.generic import UpdateView

from core.permissions import AdminRequiredMixin
from dashboard.forms import SiteSettingsForm
from site_settings.models import SiteSettings


class SettingsUpdateView(AdminRequiredMixin, UpdateView):
    model = SiteSettings
    template_name = "dashboard/settings/settings_form.html"
    form_class = SiteSettingsForm
    success_url = reverse_lazy("dashboard:settings_updateview")

    def get_object(self, queryset=None):
        return SiteSettings.get_settings()

from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from slider.models import Slider
from dashboard.forms import SliderForm


class SliderListView(LoginRequiredMixin, ListView):
    model = Slider
    template_name = "dashboard/slider/slider_listview.html"
    context_object_name = "slides"
    paginate_by = 15

    def get_queryset(self):
        return Slider.objects.order_by("id")


class SliderCreateView(LoginRequiredMixin, CreateView):
    model = Slider
    template_name = "dashboard/slider/slider_createview.html"
    form_class = SliderForm
    success_url = reverse_lazy("dashboard:slider_listview")


class SliderUpdateView(LoginRequiredMixin, UpdateView):
    model = Slider
    template_name = "dashboard/slider/slider_createview.html"
    form_class = SliderForm
    success_url = reverse_lazy("dashboard:slider_listview")
    pk_url_kwarg = "pk"


class SliderDeleteView(LoginRequiredMixin, DeleteView):
    model = Slider
    template_name = "dashboard/slider/slider_confirm_delete.html"
    success_url = reverse_lazy("dashboard:slider_listview")
    pk_url_kwarg = "pk"

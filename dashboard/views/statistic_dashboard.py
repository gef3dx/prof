from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from dashboard.forms import StatisticForm
from stats.models import Statistic


class StatisticListView(LoginRequiredMixin, ListView):
    model = Statistic
    template_name = "dashboard/statistic/statistic_listview.html"
    context_object_name = "statistics"
    paginate_by = 15


class StatisticCreateView(LoginRequiredMixin, CreateView):
    model = Statistic
    template_name = "dashboard/statistic/statistic_createview.html"
    form_class = StatisticForm
    success_url = reverse_lazy("dashboard:statistic_listview")


class StatisticUpdateView(LoginRequiredMixin, UpdateView):
    model = Statistic
    template_name = "dashboard/statistic/statistic_createview.html"
    form_class = StatisticForm
    success_url = reverse_lazy("dashboard:statistic_listview")
    pk_url_kwarg = "pk"


class StatisticDeleteView(LoginRequiredMixin, DeleteView):
    model = Statistic
    template_name = "dashboard/statistic/statistic_confirm_delete.html"
    success_url = reverse_lazy("dashboard:statistic_listview")
    pk_url_kwarg = "pk"
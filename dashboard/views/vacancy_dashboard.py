from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.permissions import OwnerQuerysetMixin
from dashboard.forms import VacancyForm
from vacancies.models import Vacancy


class VacancyListView(LoginRequiredMixin, OwnerQuerysetMixin, ListView):
    model = Vacancy
    template_name = "dashboard/vacancy/vacancy_listview.html"
    context_object_name = "vacancies"
    paginate_by = 15
    owner_field = "profsoyuz"


class VacancyCreateView(LoginRequiredMixin, CreateView):
    model = Vacancy
    template_name = "dashboard/vacancy/vacancy_createview.html"
    form_class = VacancyForm
    success_url = reverse_lazy("dashboard:vacancy_listview")

    def form_valid(self, form):
        self.object = form.save(commit=False)
        self.object.profsoyuz = self.request.user
        self.object.save()
        return super().form_valid(form)


class VacancyUpdateView(LoginRequiredMixin, OwnerQuerysetMixin, UpdateView):
    model = Vacancy
    template_name = "dashboard/vacancy/vacancy_createview.html"
    form_class = VacancyForm
    success_url = reverse_lazy("dashboard:vacancy_listview")
    pk_url_kwarg = "pk"
    owner_field = "profsoyuz"


class VacancyDeleteView(LoginRequiredMixin, OwnerQuerysetMixin, DeleteView):
    model = Vacancy
    template_name = "dashboard/vacancy/vacancy_confirm_delete.html"
    success_url = reverse_lazy("dashboard:vacancy_listview")
    pk_url_kwarg = "pk"
    owner_field = "profsoyuz"
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from bid.models import Appeal, JoinRequest
from dashboard.forms import AppealDashboardForm, JoinDashboardForm


def is_admin(user):
    return user.is_superuser or getattr(user, "role", "") == "admin"


class OwnerQuerysetMixin:
    """Админ видит все записи, обычный пользователь — только свои."""

    def get_queryset(self):
        qs = super().get_queryset()
        if is_admin(self.request.user):
            return qs
        return qs.filter(user=self.request.user)


class AppealListView(LoginRequiredMixin, OwnerQuerysetMixin, ListView):
    model = Appeal
    template_name = "dashboard/appeal/appeal_listview.html"
    context_object_name = "appeals"
    paginate_by = 15


class AppealDetailView(LoginRequiredMixin, OwnerQuerysetMixin, DetailView):
    model = Appeal
    template_name = "dashboard/appeal/appeal_detailview.html"
    context_object_name = "appeal"
    pk_url_kwarg = "pk"


class AppealCreateView(LoginRequiredMixin, CreateView):
    model = Appeal
    template_name = "dashboard/appeal/appeal_createview.html"
    form_class = AppealDashboardForm
    success_url = reverse_lazy("dashboard:appeal_listview")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class AppealUpdateView(LoginRequiredMixin, OwnerQuerysetMixin, UpdateView):
    model = Appeal
    template_name = "dashboard/appeal/appeal_createview.html"
    form_class = AppealDashboardForm
    success_url = reverse_lazy("dashboard:appeal_listview")
    pk_url_kwarg = "pk"


class AppealDeleteView(LoginRequiredMixin, OwnerQuerysetMixin, DeleteView):
    model = Appeal
    template_name = "dashboard/appeal/appeal_confirm_delete.html"
    success_url = reverse_lazy("dashboard:appeal_listview")
    pk_url_kwarg = "pk"


class JoinListView(LoginRequiredMixin, OwnerQuerysetMixin, ListView):
    model = JoinRequest
    template_name = "dashboard/join/join_listview.html"
    context_object_name = "joins"
    paginate_by = 15


class JoinDetailView(LoginRequiredMixin, OwnerQuerysetMixin, DetailView):
    model = JoinRequest
    template_name = "dashboard/join/join_detailview.html"
    context_object_name = "join"
    pk_url_kwarg = "pk"


class JoinCreateView(LoginRequiredMixin, CreateView):
    model = JoinRequest
    template_name = "dashboard/join/join_createview.html"
    form_class = JoinDashboardForm
    success_url = reverse_lazy("dashboard:join_listview")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class JoinUpdateView(LoginRequiredMixin, OwnerQuerysetMixin, UpdateView):
    model = JoinRequest
    template_name = "dashboard/join/join_createview.html"
    form_class = JoinDashboardForm
    success_url = reverse_lazy("dashboard:join_listview")
    pk_url_kwarg = "pk"


class JoinDeleteView(LoginRequiredMixin, OwnerQuerysetMixin, DeleteView):
    model = JoinRequest
    template_name = "dashboard/join/join_confirm_delete.html"
    success_url = reverse_lazy("dashboard:join_listview")
    pk_url_kwarg = "pk"


# Backward compatibility: старые имена (общий список заявок).
BidListView = AppealListView
BidDetailView = AppealDetailView

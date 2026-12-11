from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from dashboard.forms.user_form import UserForm
from users.models import CustomUser


class UserListView(LoginRequiredMixin, ListView):
    model = CustomUser
    template_name = "dashboard/users/user_listview.html"
    context_object_name = "users"
    paginate_by = 15

    def get_queryset(self):
        return CustomUser.objects.order_by("id")


class UserCreateView(LoginRequiredMixin, CreateView):
    model = CustomUser
    template_name = "dashboard/users/user_createview.html"
    form_class = UserForm
    success_url = reverse_lazy("dashboard:user_listview")


class UserUpdateView(LoginRequiredMixin, UpdateView):
    model = CustomUser
    template_name = "dashboard/users/user_createview.html"
    form_class = UserForm
    success_url = reverse_lazy("dashboard:user_listview")
    pk_url_kwarg = "pk"


class UserDeleteView(LoginRequiredMixin, DeleteView):
    model = CustomUser
    template_name = "dashboard/users/user_confirm_delete.html"
    success_url = reverse_lazy("dashboard:user_listview")
    pk_url_kwarg = "pk"

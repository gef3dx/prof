from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.permissions import AdminRequiredMixin
from dashboard.forms.user_form import UserForm
from users.models import CustomUser


class UserListView(AdminRequiredMixin, ListView):
    model = CustomUser
    template_name = "dashboard/users/user_listview.html"
    context_object_name = "users"
    paginate_by = 15

    def get_queryset(self):
        return CustomUser.objects.order_by("id")


class UserCreateView(AdminRequiredMixin, CreateView):
    model = CustomUser
    template_name = "dashboard/users/user_createview.html"
    form_class = UserForm
    success_url = reverse_lazy("dashboard:user_listview")


class UserUpdateView(AdminRequiredMixin, UpdateView):
    model = CustomUser
    template_name = "dashboard/users/user_createview.html"
    form_class = UserForm
    success_url = reverse_lazy("dashboard:user_listview")
    pk_url_kwarg = "pk"


class UserDeleteView(AdminRequiredMixin, DeleteView):
    model = CustomUser
    template_name = "dashboard/users/user_confirm_delete.html"
    success_url = reverse_lazy("dashboard:user_listview")
    pk_url_kwarg = "pk"

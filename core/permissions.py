from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied


def is_admin(user):
    """Администратор — это суперпользователь или пользователь с ролью «admin»."""
    if not user or not user.is_authenticated:
        return False
    return user.is_superuser or getattr(user, "role", "") == "admin"


class AdminRequiredMixin(LoginRequiredMixin):
    """Доступ к разделу разрешён только администратору."""

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if not is_admin(request.user):
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)


class OwnerQuerysetMixin:
    """Админ работает со всеми записями, профсоюз — только со своими.

    Поле-владелец задаётся через ``owner_field`` (например ``user``,
    ``category``, ``profsoyuz`` или ``author``).
    """

    owner_field = "user"

    def get_queryset(self):
        qs = super().get_queryset()
        if is_admin(self.request.user):
            return qs
        return qs.filter(**{self.owner_field: self.request.user})

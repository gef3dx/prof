from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import PasswordChangeView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy


class DashboardPasswordChangeView(PasswordChangeView):
    template_name = "dashboard/password_change.html"
    success_url = reverse_lazy("dashboard:password_change_done")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Смена пароля"
        return context


@login_required
def password_change_done(request):
    return render(request, "dashboard/password_change_done.html")


def dashboard_login(request):
    if request.user.is_authenticated:
        return redirect("dashboard:index")

    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        if not email or not password:
            return render(request, "dashboard/login.html", {"error": "Заполните все поля"})
        user = authenticate(request, email=BaseUserManager.normalize_email(email), password=password)
        if user is not None:
            login(request, user)
            next_url = request.GET.get("next", "dashboard:index")
            return redirect(next_url)
        return render(request, "dashboard/login.html", {"error": "Неверный e-mail или пароль"})

    return render(request, "dashboard/login.html")


def dashboard_logout(request):
    logout(request)
    return redirect("dashboard:login")

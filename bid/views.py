from django.shortcuts import render

from .forms import AppealForm, JoinForm


def appeal_create(request):
    """Форма 'Оставить обращение' (/bid/)."""
    success = False
    if request.method == "POST":
        form = AppealForm(request.POST)
        if form.is_valid():
            form.save()
            success = True
            form = AppealForm()
    else:
        form = AppealForm()

    return render(
        request,
        "bid/appeal_form.html",
        {"form": form, "success": success},
    )


def join_create(request):
    """Форма 'Вступить в профсоюз' (/join/)."""
    success = False
    if request.method == "POST":
        form = JoinForm(request.POST)
        if form.is_valid():
            form.save()
            success = True
            form = JoinForm()
    else:
        form = JoinForm()

    return render(
        request,
        "bid/join_form.html",
        {"form": form, "success": success},
    )


# Backward compatibility: старый общий view.
def create_article(request):
    return appeal_create(request)
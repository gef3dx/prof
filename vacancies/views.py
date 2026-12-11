from django.shortcuts import get_object_or_404, render

from .models import Vacancy


def vacancy_list(request):
    vacancies = Vacancy.objects.filter(is_published=True)
    context = {"vacancies": vacancies}
    return render(request, "vacancies/vacancy_list.html", context)


def vacancy_detail(request, pk):
    vacancy = get_object_or_404(Vacancy, pk=pk, is_published=True)
    context = {"vacancy": vacancy}
    return render(request, "vacancies/vacancy_detail.html", context)
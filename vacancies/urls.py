from django.urls import path

from .views import vacancy_detail, vacancy_list

urlpatterns = [
    path("", vacancy_list, name="vacancy_list"),
    path("<int:pk>/", vacancy_detail, name="vacancy_detail"),
]
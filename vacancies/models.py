from django.db import models

from users.models import CustomUser


class Vacancy(models.Model):
    """Модель вакансии"""

    profsoyuz = models.ForeignKey(
        CustomUser,
        verbose_name="Профсоюз",
        on_delete=models.CASCADE,
        related_name="vacancies",
    )
    position = models.CharField(verbose_name="Должность", max_length=200)
    description = models.CharField(
        verbose_name="Краткое описание", max_length=300, blank=True
    )
    salary = models.CharField(verbose_name="Зарплата", max_length=100, blank=True)
    schedule = models.CharField(verbose_name="График работы", max_length=100, blank=True)
    experience = models.CharField(verbose_name="Опыт работы", max_length=100, blank=True)
    education = models.CharField(verbose_name="Образование", max_length=150, blank=True)
    address = models.CharField(verbose_name="Место работы", max_length=200, blank=True)
    duties = models.TextField(verbose_name="Обязанности", blank=True)
    requirements = models.TextField(verbose_name="Требования", blank=True)
    conditions = models.TextField(verbose_name="Условия работы", blank=True)
    is_published = models.BooleanField(verbose_name="Опубликовано", default=True)
    published_date = models.DateTimeField(
        verbose_name="Дата публикации", auto_now_add=True
    )

    def __str__(self):
        return f"{self.position} — {self.profsoyuz}"

    class Meta:
        verbose_name = "Вакансия"
        verbose_name_plural = "Вакансии"
        ordering = ["-published_date", "-id"]
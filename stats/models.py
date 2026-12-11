from django.db import models


class Statistic(models.Model):
    """Статистика на главной странице"""

    number = models.CharField(
        verbose_name="Цифра", max_length=20, help_text="Например: 35, >19, 122"
    )
    title = models.CharField(
        verbose_name="Подпись", max_length=100, help_text="Например: лет, млн человек"
    )
    description = models.TextField(
        verbose_name="Описание", blank=True, max_length=300
    )
    order = models.PositiveIntegerField(verbose_name="Порядок", default=0)
    is_active = models.BooleanField(verbose_name="Отображать", default=True)

    def __str__(self):
        return f"{self.number} {self.title}".strip()

    class Meta:
        verbose_name = "Статистика"
        verbose_name_plural = "Статистика"
        ordering = ["order", "id"]
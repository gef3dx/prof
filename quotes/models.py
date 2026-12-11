from django.db import models


class Quote(models.Model):
    """Цитата в блоке на главной странице"""

    text = models.TextField(verbose_name="Текст цитаты")
    avatar = models.ImageField(
        upload_to="quotes/",
        verbose_name="Фото",
        blank=True,
        null=True,
        help_text="Квадратное фото автора",
    )
    author_name = models.CharField(verbose_name="Имя автора", max_length=150)
    author_post = models.CharField(
        verbose_name="Должность автора", max_length=150, blank=True
    )
    order = models.PositiveIntegerField(verbose_name="Порядок", default=0)
    is_active = models.BooleanField(verbose_name="Отображать", default=True)

    def __str__(self):
        return self.author_name

    class Meta:
        verbose_name = "Цитата"
        verbose_name_plural = "Цитаты"
        ordering = ["order", "id"]
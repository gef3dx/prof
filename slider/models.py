from django.db import models


class Slider(models.Model):
    """Модель слайда"""

    title = models.CharField(verbose_name="Заголовок слайда", max_length=200)
    description = models.CharField(verbose_name="Текст слайда", max_length=200)
    img = models.ImageField(
        upload_to="slide/",
        verbose_name="Картинка слайда",
        help_text="Картинка должна быть (0px x 0px) размеров",
    )
    link = models.URLField(
        verbose_name="Ссылка",
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Cлайд"
        verbose_name_plural = "Слайды"

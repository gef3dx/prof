from django.db import models


class SiteSettings(models.Model):
    site_name = models.CharField(
        verbose_name="Название сайта", max_length=200,
        default="Федерация профсоюзов РСО-Алания"
    )
    site_description = models.TextField(
        verbose_name="Описание сайта (meta description)", max_length=500,
        default="Федерация профсоюзов Республики Северная Осетия-Алания. Защита трудовых прав работников, социальное партнёрство, профсоюзное движение.",
        blank=True,
    )
    site_keywords = models.CharField(
        verbose_name="Ключевые слова (meta keywords)", max_length=500,
        default="профсоюз, Северная Осетия, Алания, Владикавказ, защита прав работников, трудовые права, профсоюзное движение, социальное партнёрство",
        blank=True,
    )
    yandex_verification = models.CharField(
        verbose_name="Yandex verification", max_length=200, blank=True, default=""
    )
    phone = models.CharField(
        verbose_name="Телефон", max_length=50, default="+7 (8672) 53-45-67"
    )
    email = models.CharField(
        verbose_name="Email", max_length=100, default="fpso@mail.ru"
    )
    address = models.CharField(
        verbose_name="Адрес", max_length=300,
        default="г. Владикавказ, пр. Мира, 25"
    )
    working_hours = models.CharField(
        verbose_name="Часы работы", max_length=100,
        default="пн-пт: 9:00-18:00"
    )
    copyright_year = models.IntegerField(
        verbose_name="Год в копирайте", default=2025
    )

    class Meta:
        verbose_name = "Настройки сайта"
        verbose_name_plural = "Настройки сайта"

    def __str__(self):
        return self.site_name

    @classmethod
    def get_settings(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

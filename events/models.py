from django.conf import settings
from django.db import models


class Event(models.Model):
    """Событие календаря."""

    title = models.CharField(verbose_name="Название", max_length=250)
    description = models.TextField(verbose_name="Описание", blank=True)
    location = models.CharField(verbose_name="Место проведения", max_length=250, blank=True)
    start_at = models.DateTimeField(verbose_name="Начало")
    end_at = models.DateTimeField(verbose_name="Окончание", blank=True, null=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="Автор",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    created_at = models.DateTimeField(verbose_name="Создано", auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Событие"
        verbose_name_plural = "События"
        ordering = ["start_at"]


class Announcement(models.Model):
    """Объявление. Уведомление о нём приходит пользователям в Dashboard."""

    title = models.CharField(verbose_name="Заголовок", max_length=250)
    text = models.TextField(verbose_name="Текст")
    is_published = models.BooleanField(verbose_name="Опубликовано", default=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="Автор",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    created_at = models.DateTimeField(verbose_name="Создано", auto_now_add=True)

    def __str__(self):
        return self.title

    def is_read_by(self, user):
        if not user or not user.is_authenticated:
            return False
        return AnnouncementRead.objects.filter(announcement=self, user=user).exists()

    class Meta:
        verbose_name = "Объявление"
        verbose_name_plural = "Объявления"
        ordering = ["-created_at"]


class AnnouncementRead(models.Model):
    """Факт прочтения объявления пользователем."""

    announcement = models.ForeignKey(
        Announcement, verbose_name="Объявление", on_delete=models.CASCADE, related_name="reads"
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, verbose_name="Пользователь", on_delete=models.CASCADE
    )
    read_at = models.DateTimeField(verbose_name="Прочитано", auto_now_add=True)

    def __str__(self):
        return f"{self.user} — {self.announcement}"

    class Meta:
        verbose_name = "Прочтение объявления"
        verbose_name_plural = "Прочтения объявлений"
        constraints = [
            models.UniqueConstraint(
                fields=["announcement", "user"], name="unique_announcement_user"
            )
        ]

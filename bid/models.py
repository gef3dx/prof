from django.db import models

from users.models import CustomUser


class BaseRequest(models.Model):
    """Общая база для заявок и обращений: данные заявителя и контакты."""

    name = models.CharField(verbose_name="Имя", max_length=20)
    first_name = models.CharField(verbose_name="Фамилия", max_length=20)
    patronymic = models.CharField(
        verbose_name="Отчество", max_length=20, blank=True
    )
    phone = models.CharField(verbose_name="Номер телефона", max_length=20, default="")
    email = models.EmailField(verbose_name="Email", max_length=100, default="")
    consent = models.BooleanField(
        verbose_name="Согласие на обработку персональных данных", default=False
    )
    user = models.ForeignKey(
        CustomUser, verbose_name="Профсоюз", on_delete=models.CASCADE
    )
    date_bid = models.DateTimeField(verbose_name="Дата подачи", auto_now_add=True)

    def get_full_name(self):
        return " ".join(
            part for part in (self.first_name, self.name, self.patronymic) if part
        ).strip()

    def __str__(self):
        return self.get_full_name()

    class Meta:
        abstract = True
        ordering = ["-date_bid"]


class Appeal(BaseRequest):
    """Обращение в федерацию."""

    them = models.CharField(
        verbose_name="Тема", max_length=200, help_text="Укажите тему"
    )
    text_bid = models.TextField(verbose_name="Текст")

    def __str__(self):
        return self.them

    class Meta:
        verbose_name = "Обращение"
        verbose_name_plural = "Обращения"
        ordering = ["-date_bid"]


class JoinRequest(BaseRequest):
    """Заявка на вступление в профсоюз."""

    position = models.CharField(
        verbose_name="Должность заявителя", max_length=150, default=""
    )
    workplace = models.CharField(verbose_name="Место работы", max_length=250, default="")
    request_text = models.TextField(
        verbose_name="Заявка на вступление в профсоюз",
        default="",
        help_text="Напишите текст заявки. Например: «Прошу принять меня в члены Профсоюза...»",
    )
    obligations_agree = models.BooleanField(
        verbose_name="Обязуюсь выполнять Устав профсоюза, уплачивать членские взносы и участвовать в деятельности организации",
        default=False,
    )

    class Meta:
        verbose_name = "Заявка на вступление"
        verbose_name_plural = "Заявки на вступление"
        ordering = ["-date_bid"]

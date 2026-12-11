from django import forms

from core.mixins import StyledFormMixin

from .models import Appeal, JoinRequest


class AppealForm(StyledFormMixin, forms.ModelForm):
    consent = forms.BooleanField(
        label="Согласие на обработку персональных данных",
        required=True,
        error_messages={
            "required": "Необходимо дать согласие на обработку персональных данных"
        },
    )

    class Meta:
        model = Appeal
        fields = [
            "user",
            "name",
            "first_name",
            "patronymic",
            "phone",
            "email",
            "them",
            "text_bid",
            "consent",
        ]
        widgets = {
            "phone": forms.TextInput(
                attrs={"type": "tel", "placeholder": "+7 (___) ___-__-__"}
            ),
            "email": forms.EmailInput(
                attrs={"placeholder": "example@mail.ru"}
            ),
            "patronymic": forms.TextInput(
                attrs={"placeholder": "Отчество (при наличии)"}
            ),
            "name": forms.TextInput(
                attrs={"placeholder": "Иван"}
            ),
            "first_name": forms.TextInput(
                attrs={"placeholder": "Иванов"}
            ),
            "them": forms.TextInput(
                attrs={"placeholder": "Кратко опишите тему обращения"}
            ),
            "text_bid": forms.Textarea(
                attrs={"placeholder": "Опишите ваше обращение подробнее"}
            ),
        }
        help_texts = {
            "user": "Выберите профсоюзную организацию, в которую вы обращаетесь",
        }


class JoinForm(StyledFormMixin, forms.ModelForm):
    consent = forms.BooleanField(
        label="Согласие на обработку персональных данных",
        required=True,
        error_messages={
            "required": "Необходимо дать согласие на обработку персональных данных"
        },
    )
    obligations_agree = forms.BooleanField(
        label="Обязуюсь выполнять Устав профсоюза, уплачивать членские взносы и участвовать в деятельности организации",
        required=True,
        error_messages={"required": "Необходимо принять обязательства"},
    )

    class Meta:
        model = JoinRequest
        fields = [
            "user",
            "name",
            "first_name",
            "patronymic",
            "position",
            "workplace",
            "phone",
            "email",
            "request_text",
            "obligations_agree",
            "consent",
        ]
        widgets = {
            "phone": forms.TextInput(
                attrs={"type": "tel", "placeholder": "+7 (___) ___-__-__"}
            ),
            "email": forms.EmailInput(
                attrs={"placeholder": "example@mail.ru"}
            ),
            "patronymic": forms.TextInput(
                attrs={"placeholder": "Отчество (при наличии)"}
            ),
            "name": forms.TextInput(
                attrs={"placeholder": "Иван"}
            ),
            "first_name": forms.TextInput(
                attrs={"placeholder": "Иванов"}
            ),
            "position": forms.TextInput(
                attrs={"placeholder": "Ваша должность"}
            ),
            "workplace": forms.TextInput(
                attrs={"placeholder": "Место работы"}
            ),
            "request_text": forms.Textarea(
                attrs={"placeholder": "Прошу принять меня в члены Профсоюза..."}
            ),
        }
        help_texts = {
            "user": "Выберите профсоюзную организацию, в которую хотите вступить",
        }


# Backward compatibility: старое имя формы (использовалось в одной общей форме).
BidForm = AppealForm
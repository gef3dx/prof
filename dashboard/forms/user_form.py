from django import forms

from core.mixins import StyledFormMixin
from users.models import CustomUser


class UserForm(StyledFormMixin, forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput,
        required=False,
        label="Пароль",
        help_text="Оставьте пустым, чтобы не менять",
    )

    class Meta:
        model = CustomUser
        fields = [
            "prof_name",
            "role",
            "username",
            "last_name",
            "first_name",
            "email",
            "phone",
            "is_active",
            "is_staff",
            "is_superuser",
        ]

    def save(self, commit=True):
        user = super().save(commit=False)
        password = self.cleaned_data.get("password")
        if password:
            user.set_password(password)
        if commit:
            user.save()
        return user

from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


class UserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email is Required')
        user = self.model(email=self.normalize_email(email), **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff = True')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser = True')

        return self.create_user(email, password, **extra_fields)

    def get_by_natural_key(self, email):
        return self.get(**{self.model.USERNAME_FIELD: email.lower()})


class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ("prof", "Профсоюз"),
        ("admin", "Администратор"),
    ]

    objects = UserManager()

    prof_name =  models.CharField(verbose_name="Профсоюз", max_length=250, unique=True)
    email = models.EmailField(verbose_name="Электронная почта", unique=True)
    phone = models.CharField(verbose_name="Телефон", max_length=15, unique=True)
    role = models.CharField(verbose_name="Роль пользователя", max_length=15, default="Клиент", choices=ROLE_CHOICES,
                            help_text="Выберите роль пользователю для работы с панелью")

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.prof_name

    @property
    def is_admin(self):
        return self.is_superuser or self.role == "admin"

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

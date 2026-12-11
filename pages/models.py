import uuid

from ckeditor_uploader.fields import RichTextUploadingField
from django.core.validators import FileExtensionValidator
from django.db import models
from pytils.translit import slugify


class Page(models.Model):
    """Модель страницы"""

    title = models.CharField(verbose_name="Заголовок страницы", max_length=250)
    description = models.CharField(
        verbose_name="Краткое описание страницы", max_length=250
    )
    keywords = models.CharField(verbose_name="Ключевые слова страницы", max_length=250)
    content = RichTextUploadingField()
    img = models.ImageField(
        upload_to="page/", verbose_name="Картинка страницы", null=True, blank=True
    )
    slug = models.SlugField(
        verbose_name="Ссылка страницы",
        unique=True,
        help_text="Оно должно состоять из латинских букв, цифр, дефисов или подчеркиваний",
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "Страница"
        verbose_name_plural = "Страницы"


class PageFile(models.Model):
    page = models.ForeignKey(
        Page, verbose_name="Страница", on_delete=models.CASCADE, related_name="files"
    )
    file = models.FileField(
        upload_to="uploads/",
        verbose_name="Файл",
        validators=[
            FileExtensionValidator(
                allowed_extensions=["pdf", "doc", "xlsx", "docx", "zip", "rar"]
            )
        ],
    )

    class Meta:
        verbose_name = "Файл страницы"
        verbose_name_plural = "Файлы страницы"

    def __str__(self):
        return f"{self.page.title} - {self.file.name}"

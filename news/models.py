import io
import re
import uuid
from datetime import datetime

from ckeditor_uploader.fields import RichTextUploadingField
from django.core.files.base import ContentFile
from django.db import models
from PIL import Image

from users.models import CustomUser


TRANSLIT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e",
    "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "kh", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "shch",
    "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya",
}


def slugify_title(title):
    s = title.lower()
    for cyr, lat in TRANSLIT.items():
        s = s.replace(cyr, lat)
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"[\s-]+", "-", s).strip("-")
    return s or "untitled"


def _webp(img_field, folder, name):
    """Конвертирует изображение в WebP и сохраняет в storage по rel_path."""
    img = Image.open(img_field)
    img = img.convert("RGB")
    buf = io.BytesIO()
    img.save(buf, format="WEBP", quality=85)
    rel_path = f"{folder}/{name}.webp"
    img_field.storage.save(rel_path, ContentFile(buf.getvalue()))
    img_field.name = rel_path
    img_field._committed = True


class News(models.Model):
    """Модель новости"""

    title = models.CharField(verbose_name="Заголовок новости", max_length=200)
    description = models.CharField(verbose_name="Краткое описание", max_length=200)
    category = models.ForeignKey(
        CustomUser, verbose_name="Категория", on_delete=models.CASCADE
    )
    content = RichTextUploadingField(verbose_name="Контент")
    img = models.ImageField(
        upload_to="news/", verbose_name="Картинка новости", null=True, blank=True
    )
    slug = models.SlugField(
        verbose_name="URL", max_length=255, unique=True, blank=True
    )
    is_published = models.BooleanField(verbose_name="Опубликовано", default=True)
    published_date = models.DateTimeField(verbose_name="Дата публикации", auto_now=True)

    def __str__(self):
        date = str(self.published_date)[:16]
        return f"{date} - {self.category} - {self.title}"

    def save(self, *args, **kwargs):
        if self.img and not self.img._committed:
            date_str = datetime.now().strftime("%Y-%m-%d")
            _webp(self.img, f"news/{date_str}", date_str)
        if not self.slug:
            self.slug = slugify_title(self.title)
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "Новость"
        verbose_name_plural = "Новости"
        ordering = ["-published_date"]


class NewsGallery(models.Model):
    news = models.ForeignKey(
        News, verbose_name="Новость", on_delete=models.CASCADE, related_name="gallery"
    )
    image = models.ImageField(
        upload_to="news/gallery/", verbose_name="Изображение"
    )

    class Meta:
        verbose_name = "Изображение галереи"
        verbose_name_plural = "Изображения галереи"

    def __str__(self):
        return f"{self.news.title} - {self.id}"

    def save(self, *args, **kwargs):
        if self.image and not self.image._committed and self.news_id:
            date_str = self.news.published_date.strftime("%Y-%m-%d")
            rand = uuid.uuid4().hex[:12]
            _webp(self.image, f"news/{date_str}/gallery", rand)
        super().save(*args, **kwargs)

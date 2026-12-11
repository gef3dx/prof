import io
import json
import os
import re
from datetime import datetime

from django.conf import settings
from django.core.files import File
from django.utils import timezone

from news.models import News, NewsGallery, slugify_title
from users.models import CustomUser

HERE = os.path.join(settings.BASE_DIR, "data-prof")
JSON_PATH = os.path.join(HERE, "output", "news_2022_2026.json")
BASE = os.path.join(HERE, "output", "news_images")

MONTHS = {
    "января": 1, "февраля": 2, "марта": 3, "апреля": 4, "мая": 5,
    "июня": 6, "июля": 7, "августа": 8, "сентября": 9, "октября": 10,
    "ноября": 11, "декабря": 12,
}

SKIP_IDS = {2}  # уже импортирована вручную


def parse_date(s):
    m = re.match(r"(\d{1,2})\s+(\w+)\s+(\d{4})", s or "")
    if not m:
        return None
    day, mon, year = m.groups()
    if mon not in MONTHS:
        return None
    return timezone.make_aware(
        datetime(int(year), MONTHS[mon], int(day), 12, 0)
    )


def local_images(news_id):
    folder = os.path.join(BASE, str(news_id))
    if os.path.isdir(folder):
        files = [f for f in os.listdir(folder)
                 if f.lower().endswith((".jpg", ".jpeg", ".png"))]
        files.sort()
        return [os.path.join(folder, f) for f in files]
    single = os.path.join(BASE, f"{news_id}_1.jpg")
    if os.path.isfile(single):
        return [single]
    return []


def make_slug(item, existing_slugs):
    url = item.get("url", "")
    seg = url.rstrip("/").rsplit("/", 1)[-1]
    base = seg if re.match(r"^[a-z0-9-]+$", seg) else slugify_title(item["title"])
    slug, n = base, 1
    while slug in existing_slugs:
        n += 1
        slug = f"{base}-{n}"
    return slug


def main():
    with io.open(JSON_PATH, encoding="utf-8") as f:
        data = json.load(f)

    admin = CustomUser.objects.filter(id=1).first() or CustomUser.objects.first()
    existing_slugs = set(News.objects.values_list("slug", flat=True))

    created = no_image = img_errors = 0
    for item in data:
        if item["id"] in SKIP_IDS:
            continue

        images = local_images(item["id"])
        pub = parse_date(item["date"])
        title = item["title"]
        slug = make_slug(item, existing_slugs)

        news = News(
            title=title,
            description=title[:200],
            category=admin,
            content=f"<p>{title}</p>",
            slug=slug,
            is_published=True,
        )

        try:
            if images:
                with open(images[0], "rb") as fh:
                    news.img = File(fh, name=os.path.basename(images[0]))
                    news.save()
            else:
                news.save()
                no_image += 1

            for p in images[1:]:
                with open(p, "rb") as fh:
                    NewsGallery.objects.create(
                        news=news, image=File(fh, name=os.path.basename(p))
                    )
        except Exception as e:
            img_errors += 1
            News.objects.filter(pk=news.pk).delete()
            print(f"[id={item['id']}] ОШИБКА: {e}")
            continue

        if pub:
            News.objects.filter(pk=news.pk).update(published_date=pub)

        existing_slugs.add(news.slug)
        created += 1
        print(f"created pk={news.pk} id={item['id']} imgs={len(images)} date={pub} slug={news.slug}")

    print(f"ИТОГО: created={created} no_image={no_image} img_errors={img_errors}")


main()

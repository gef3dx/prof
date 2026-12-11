import io
import json
import os
import sys
import time

from django.conf import settings
from django.utils import timezone

sys.path.insert(0, os.path.join(str(settings.BASE_DIR), "data-prof"))
from script import fetch, parse_article  # noqa: E402

from news.models import News  # noqa: E402

JSON_PATH = os.path.join(str(settings.BASE_DIR), "data-prof", "output", "news_2022_2026.json")


def url_slug(url):
    return url.rstrip("/").rsplit("/", 1)[-1]


def main():
    with io.open(JSON_PATH, encoding="utf-8") as f:
        data = json.load(f)

    updated = failed = 0
    for item in data:
        try:
            parsed = parse_article(item["url"], item["id"])
            content = parsed.get("content", "").strip()
            if not content:
                print(f"[id={item['id']}] пустой контент: {item['url']}")
                failed += 1
                continue
            item["content"] = content
        except Exception as e:
            print(f"[id={item['id']}] ОШИБКА: {e}")
            failed += 1
            continue

        news = News.objects.filter(slug=url_slug(item["url"])).first()
        if news is None and item["id"] == 2:
            news = News.objects.filter(pk=1).first()
        if news is not None:
            News.objects.filter(pk=news.pk).update(content=content)
            print(f"[id={item['id']}] pk={news.pk} content={len(content)} chars")
        else:
            print(f"[id={item['id']}] НЕТ новости в БД по slug {url_slug(item['url'])}")
            failed += 1

        updated += 1
        time.sleep(0.4)

    with io.open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"ИТОГО: updated={updated} failed={failed}")


main()

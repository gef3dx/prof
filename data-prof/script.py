import os
import json
import time
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://profsouz-alania.ru/"
OUTPUT_DIR = "output"
JSON_PATH = os.path.join(OUTPUT_DIR, "news_2022_2026.json")
IMAGES_ROOT = os.path.join(OUTPUT_DIR, "news_images")

os.makedirs(IMAGES_ROOT, exist_ok=True)

# Список путей/имен, которые нужно игнорировать
IGNORED_PATHS = [
    "/images/qr59922289.png",
    "/images/logo1.jpg",
]


def is_ignored_image(img_url: str) -> bool:
    parsed = urlparse(img_url)
    path = parsed.path
    # игнорируем, если полный путь совпадает или заканчивается на один из IGNORED_PATHS
    for ign in IGNORED_PATHS:
        if path == ign or path.endswith(ign):
            return True
    return False


def fetch(url, params=None):
    resp = requests.get(url, params=params, timeout=15)
    resp.raise_for_status()
    return resp.text


def get_news_list_page(start: int) -> BeautifulSoup:
    html = fetch(BASE_URL, params={"start": start})
    return BeautifulSoup(html, "html.parser")


def extract_more_links(soup: BeautifulSoup):
    links = []
    for a in soup.find_all("a"):
        text = a.get_text(strip=True)
        if "Подробнее" in text:
            href = a.get("href")
            if not href:
                continue
            full = urljoin(BASE_URL, href)
            links.append(full)
    return links


def parse_article(url: str, article_id: int):
    html = fetch(url)
    soup = BeautifulSoup(html, "html.parser")

    title_tag = soup.find("h1") or soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else ""

    date_text = ""
    time_tag = soup.find("time")
    if time_tag:
        date_text = time_tag.get_text(strip=True)
    else:
        candidate = soup.find("span", class_="article-info-term")
        if candidate:
            date_text = candidate.get_text(strip=True)

    img_tags = soup.find_all("img")
    img_urls = []
    for img in img_tags:
        src = img.get("src")
        if not src or src.startswith("data:"):
            continue
        full_src = urljoin(BASE_URL, src)
        if is_ignored_image(full_src):
            continue
        img_urls.append(full_src)

    body = soup.find("div", itemprop="articleBody")
    content = body.decode_contents().strip() if body else ""

    return {
        "id": article_id,
        "url": url,
        "title": title,
        "date": date_text,
        "content": content,
        "images": img_urls,
    }


def save_images_for_article(article):
    article_id = article["id"]
    img_urls = article["images"]
    if not img_urls:
        return

    if len(img_urls) > 1:
        folder = os.path.join(IMAGES_ROOT, str(article_id))
    else:
        folder = IMAGES_ROOT

    os.makedirs(folder, exist_ok=True)

    for idx, img_url in enumerate(img_urls, start=1):
        try:
            r = requests.get(img_url, timeout=20)
            r.raise_for_status()
        except Exception as e:
            print(f"[{article_id}] ошибка скачивания {img_url}: {e}")
            continue

        content_type = r.headers.get("content-type", "")
        ext = "jpg"
        if "png" in content_type:
            ext = "png"
        elif "jpeg" in content_type:
            ext = "jpg"

        filename = f"{article_id}_{idx}.{ext}"
        path = os.path.join(folder, filename)

        if os.path.exists(path):
            continue

        with open(path, "wb") as f:
            f.write(r.content)

        print(f"[{article_id}] сохранено изображение {path}")


def main():
    articles = []
    article_id = 1
    start = 0

    while True:
        print(f"Парсим страницу start={start}")
        soup = get_news_list_page(start)
        more_links = extract_more_links(soup)
        if not more_links:
            print("Ссылок 'Подробнее' не найдено, видимо конец списка.")
            break

        for link in more_links:
            print(f"  Обработка новости {article_id}: {link}")
            try:
                art = parse_article(link, article_id)
            except Exception as e:
                print(f"  Ошибка при парсинге статьи {link}: {e}")
                continue

            year = None
            for token in art["date"].split():
                if token.isdigit() and len(token) == 4:
                    year = int(token)
                    break

            if year is None or year < 2022 or year > 2026:
                print(f"  Пропускаем (год вне диапазона): {art['date']}")
            else:
                articles.append(art)
                save_images_for_article(art)
                article_id += 1

            time.sleep(0.5)

        start += 10
        time.sleep(1)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)

    print(f"Готово. Всего новостей: {len(articles)}")
    print(f"JSON: {JSON_PATH}")
    print(f"Картинки: {IMAGES_ROOT}")


if __name__ == "__main__":
    main()

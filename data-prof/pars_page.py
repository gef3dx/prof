"""
Парсер страниц сайта profsouz-alania.ru (раздел «Федерация» и связанные страницы).

- Обходит страницы, начиная с /federatsiya, и следует по всем внутренним ссылкам.
- Сохраняет текст каждой страницы в JSON-файл в папке с её ID.
- Картинки и footer не сохраняются.
"""

import hashlib
import json
import os
import re
import time
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

# --------------------------- НАСТРОЙКИ ---------------------------
START_URL = "https://profsouz-alania.ru/federatsiya"
OUTPUT_DIR = "pages_output"
DOMAIN = "profsouz-alania.ru"
REQUEST_DELAY = 0.5          # пауза между запросами, сек
MAX_PAGES = 200              # защита от бесконечного обхода
# -----------------------------------------------------------------


def get_page_id(url: str) -> str:
    """Стабильный ID страницы на основе URL."""
    return hashlib.md5(url.encode("utf-8")).hexdigest()[:12]


def slugify(text: str) -> str:
    text = (text or "").lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def fetch_soup(url: str) -> BeautifulSoup:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/122.0 Safari/537.36"
        )
    }
    resp = requests.get(url, headers=headers, timeout=30)
    resp.raise_for_status()
    resp.encoding = resp.apparent_encoding or "utf-8"
    return BeautifulSoup(resp.text, "html.parser")


def extract_links(base_url: str, soup: BeautifulSoup) -> set:
    """Собираем все внутренние ссылки, которые могут быть HTML-страницами."""
    links = set()
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        if not href or href.startswith(("mailto:", "tel:", "javascript:")):
            continue

        full = urljoin(base_url, href).split("#")[0].rstrip("/")
        parsed = urlparse(full)

        # только тот же домен
        if parsed.netloc != DOMAIN:
            continue

        # отсекаем ссылки на файлы
        if re.search(
            r"\.(jpg|jpeg|png|gif|svg|pdf|docx?|xlsx?|zip|rar|mp4|mp3|css|js)$",
            parsed.path,
            re.I,
        ):
            continue

        # отсекаем типичные системные пути Joomla
        if any(
            seg in parsed.path
            for seg in ("/component/", "/administrator/", "/api/", "/cache/")
        ):
            continue

        links.add(full)
    return links


def extract_meta(soup: BeautifulSoup):
    """title / description / keywords из <head>."""
    title = soup.title.get_text(strip=True) if soup.title else ""

    desc = ""
    m = soup.find("meta", attrs={"name": re.compile(r"^description$", re.I)})
    if m and m.get("content"):
        desc = m["content"].strip()

    kw = ""
    m = soup.find("meta", attrs={"name": re.compile(r"^keywords$", re.I)})
    if m and m.get("content"):
        kw = m["content"].strip()

    return title, desc, kw


def clean_soup(soup: BeautifulSoup) -> BeautifulSoup:
    """Убираем footer/header/nav/script/style — всё, что не контент."""
    for tag in soup.find_all(["script", "style", "noscript", "footer", "header", "nav"]):
        tag.decompose()

    junk_re = re.compile(r"(footer|header|nav|menu|breadcrumb|sidebar)", re.I)
    for tag in soup.find_all(class_=junk_re):
        tag.decompose()
    for tag in soup.find_all(id=junk_re):
        tag.decompose()

    return soup


def extract_content(soup: BeautifulSoup) -> str:
    """Текст основного контента без картинок."""
    main = (
        soup.find("main")
        or soup.find("article")
        or soup.find("div", class_=re.compile(r"(content|main)", re.I))
        or soup.find("div", id=re.compile(r"(content|main)", re.I))
        or soup.body
    )
    if not main:
        return ""

    # удаляем картинки и медиа
    for el in main.find_all(["img", "picture", "svg", "video", "iframe", "figure"]):
        el.decompose()

    # ещё раз убираем возможные хвосты
    for tag in main.find_all(["script", "style", "noscript", "footer", "nav"]):
        tag.decompose()
    for tag in main.find_all(class_=re.compile(r"footer", re.I)):
        tag.decompose()

    text = main.get_text(separator="\n", strip=True)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{2,}", "\n", text)
    return text.strip()


def process_page(url: str):
    soup = fetch_soup(url)

    # 1) Сначала собираем ссылки — пока soup не почищен
    child_links = extract_links(url, soup)

    # 2) Чистим и извлекаем данные
    clean_soup(soup)
    title, description, keywords = extract_meta(soup)
    content = extract_content(soup)

    page_id = get_page_id(url)
    slug = slugify(title) or page_id

    data = {
        "id": page_id,
        "url": url,
        "title": title,
        "description": description,
        "keywords": keywords,
        "content": content,
        "slug": slug,
        "img": None,
        "files": [],
    }

    page_dir = os.path.join(OUTPUT_DIR, page_id)
    os.makedirs(page_dir, exist_ok=True)
    json_path = os.path.join(page_dir, "page.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"  ✔ {title[:60]!r}  ->  {json_path}")
    return child_links


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    visited = set()
    queue = [START_URL]

    while queue and len(visited) < MAX_PAGES:
        url = queue.pop(0)
        if url in visited:
            continue
        visited.add(url)

        print(f"[{len(visited)}] {url}")
        try:
            children = process_page(url)
        except Exception as e:
            print(f"  ✖ ошибка: {e}")
            continue

        for link in children:
            if link not in visited:
                queue.append(link)

        time.sleep(REQUEST_DELAY)

    print(f"\nГотово. Обработано страниц: {len(visited)}")


if __name__ == "__main__":
    main()

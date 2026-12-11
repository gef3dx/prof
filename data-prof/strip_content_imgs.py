from bs4 import BeautifulSoup

from news.models import News

changed = 0
for n in News.objects.all():
    if "<img" not in n.content:
        continue
    soup = BeautifulSoup(n.content, "html.parser")
    for img in soup.find_all("img"):
        parent = img.parent
        img.decompose()
        if (
            parent is not None
            and parent.name == "a"
            and not parent.get_text(strip=True)
            and not parent.find_all(["img", "iframe", "video", "audio"])
        ):
            parent.decompose()
    new_content = str(soup).strip()
    if new_content != n.content:
        News.objects.filter(pk=n.pk).update(content=new_content)
        changed += 1

print("stripped content for:", changed, "news")

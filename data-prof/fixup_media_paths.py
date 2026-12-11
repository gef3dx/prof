import os

from django.conf import settings

from news.models import News, NewsGallery

MEDIA = settings.MEDIA_ROOT


def move(name, new):
    dest = os.path.join(MEDIA, new)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    os.rename(os.path.join(MEDIA, name), dest)


def cleanup_dirs(path):
    d = os.path.dirname(os.path.join(MEDIA, path))
    while d and d != MEDIA and d != os.path.dirname(MEDIA):
        try:
            os.rmdir(d)
        except OSError:
            break
        d = os.path.dirname(d)


moved = 0
for n in News.objects.exclude(img=""):
    name = n.img.name
    if name.startswith("news/news/"):
        new = name[len("news/"):]
        move(name, new)
        News.objects.filter(pk=n.pk).update(img=new)
        cleanup_dirs(name)
        moved += 1

for g in NewsGallery.objects.all():
    name = g.image.name
    if name.startswith("news/gallery/news/"):
        new = "news/" + name[len("news/gallery/news/"):]
        move(name, new)
        NewsGallery.objects.filter(pk=g.pk).update(image=new)
        cleanup_dirs(name)
        moved += 1

print("moved:", moved)

from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.shortcuts import get_object_or_404, render

from pages.models import Page
from slider.models import Slider
from users.models import CustomUser

from .models import News


def paginate_news(queryset, request, per_page=8):
    paginator = Paginator(queryset, per_page)
    page_number = request.GET.get("page")
    try:
        page_obj = paginator.get_page(page_number)
    except (PageNotAnInteger, EmptyPage):
        page_obj = paginator.get_page(1)
    return page_obj


def get_all_news_index(request):
    all_news_queryset = News.objects.filter(is_published=True)
    page_obj = paginate_news(all_news_queryset, request)

    context = {
        "page_obj": page_obj,
        "pages": Page.objects.all(),
        "slides": Slider.objects.all(),
        "prof": CustomUser.objects.all(),
    }
    return render(request, "index.html", context)


def get_all_news(request):
    all_news_queryset = News.objects.filter(is_published=True)
    page_obj = paginate_news(all_news_queryset, request)

    context = {
        "page_obj": page_obj,
        "pages": Page.objects.all(),
    }
    return render(request, "news/news.html", context)


def get_news_by_prof(request, id):
    all_news_queryset = News.objects.filter(is_published=True, category__pk=id)
    page_obj = paginate_news(all_news_queryset, request)

    prof = all_news_queryset.first()
    context = {
        "prof": prof.category if prof else None,
        "page_obj": page_obj,
        "pages": Page.objects.all(),
    }
    return render(request, "news/prof.html", context)


def get_one_news(request, slug):
    news = get_object_or_404(News, slug=slug)
    context = {
        "news": news,
    }
    return render(request, "news/one_news.html", context)

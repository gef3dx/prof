from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from bid.models import Appeal, JoinRequest
from core.permissions import is_admin
from events.models import Announcement, AnnouncementRead, Event
from news.models import News
from pages.models import Page
from slider.models import Slider


@login_required
def index(request):
    user = request.user
    admin = is_admin(user)

    read_ids = set(
        AnnouncementRead.objects.filter(user=user).values_list(
            "announcement_id", flat=True
        )
    )

    # Профсоюз видит только свой контент в новостях, заявках и обращениях.
    news_qs = News.objects.all() if admin else News.objects.filter(category=user)
    appeals_qs = Appeal.objects.all() if admin else Appeal.objects.filter(user=user)
    joins_qs = JoinRequest.objects.all() if admin else JoinRequest.objects.filter(user=user)

    context = {
        "is_admin": admin,
        "news_count": news_qs.count(),
        "appeals_count": appeals_qs.count(),
        "joins_count": joins_qs.count(),
        "bids_count": appeals_qs.count() + joins_qs.count(),
        # События и объявления профсоюз видит все.
        "events_count": Event.objects.count(),
        "announcements_count": Announcement.objects.count(),
        "latest_news": news_qs.order_by("-published_date")[:5],
        "latest_appeals": appeals_qs.order_by("-date_bid")[:5],
        "latest_joins": joins_qs.order_by("-date_bid")[:5],
        "latest_bids": list(appeals_qs.order_by("-date_bid")[:5]),
        "upcoming_events": Event.objects.filter(start_at__gte=timezone.now()).order_by("start_at")[:5],
        "latest_announcements": Announcement.objects.filter(is_published=True).order_by("-created_at")[:5],
        "read_ids": read_ids,
    }

    # Разделы сайта, доступные только администратору.
    if admin:
        context["slides_count"] = Slider.objects.count()
        context["pages_count"] = Page.objects.count()

    return render(request, "dashboard/index.html", context)

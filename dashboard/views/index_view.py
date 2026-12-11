from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from bid.models import Appeal, JoinRequest
from events.models import Announcement, AnnouncementRead, Event
from news.models import News
from pages.models import Page
from slider.models import Slider


@login_required
def index(request):
    read_ids = set(
        AnnouncementRead.objects.filter(user=request.user).values_list(
            "announcement_id", flat=True
        )
    )
    context = {
        "news_count": News.objects.count(),
        "slides_count": Slider.objects.count(),
        "pages_count": Page.objects.count(),
        "appeals_count": Appeal.objects.count(),
        "joins_count": JoinRequest.objects.count(),
        "bids_count": Appeal.objects.count() + JoinRequest.objects.count(),
        "events_count": Event.objects.count(),
        "announcements_count": Announcement.objects.count(),
        "latest_news": News.objects.order_by("-published_date")[:5],
        "latest_appeals": Appeal.objects.order_by("-date_bid")[:5],
        "latest_joins": JoinRequest.objects.order_by("-date_bid")[:5],
        "latest_bids": list(Appeal.objects.order_by("-date_bid")[:5]),
        "upcoming_events": Event.objects.filter(start_at__gte=timezone.now()).order_by("start_at")[:5],
        "latest_announcements": Announcement.objects.filter(is_published=True).order_by("-created_at")[:5],
        "read_ids": read_ids,
    }
    return render(request, "dashboard/index.html", context)

from .models import Announcement


def unread_announcements(request):
    """Непрочитанные опубликованные объявления для колокола уведомлений в Dashboard."""
    user = getattr(request, "user", None)
    if not user or not user.is_authenticated:
        return {"unread_announcements": [], "unread_announcements_count": 0}
    read_ids = set(
        user.announcementread_set.values_list("announcement_id", flat=True)
        if hasattr(user, "announcementread_set")
        else []
    )
    qs = Announcement.objects.filter(is_published=True).exclude(id__in=read_ids)
    return {
        "unread_announcements": list(qs[:5]),
        "unread_announcements_count": qs.count(),
    }

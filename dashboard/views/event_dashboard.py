import calendar
from collections import defaultdict
from datetime import date

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from dashboard.forms import AnnouncementForm, EventForm
from core.permissions import OwnerQuerysetMixin
from events.models import Announcement, AnnouncementRead, Event

RU_MONTHS = [
    "",
    "Январь",
    "Февраль",
    "Март",
    "Апрель",
    "Май",
    "Июнь",
    "Июль",
    "Август",
    "Сентябрь",
    "Октябрь",
    "Ноябрь",
    "Декабрь",
]


class EventListView(LoginRequiredMixin, ListView):
    model = Event
    template_name = "dashboard/event/event_listview.html"
    context_object_name = "events"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        today = timezone.localdate()
        try:
            year = int(self.request.GET.get("year", today.year))
            month = int(self.request.GET.get("month", today.month))
            view_date = date(year, month, 1)
        except ValueError:
            view_date = date(today.year, today.month, 1)
            year, month = view_date.year, view_date.month

        month_events = Event.objects.filter(start_at__year=year, start_at__month=month)
        by_day = defaultdict(list)
        for event in month_events:
            day = timezone.localtime(event.start_at).day
            by_day[day].append(event)

        weeks = []
        for week in calendar.Calendar(firstweekday=0).monthdayscalendar(year, month):
            weeks.append([(day, by_day.get(day, [])) for day in week])

        if month == 1:
            prev_year, prev_month = year - 1, 12
        else:
            prev_year, prev_month = year, month - 1
        if month == 12:
            next_year, next_month = year + 1, 1
        else:
            next_year, next_month = year, month + 1

        context.update(
            {
                "weeks": weeks,
                "view_year": year,
                "view_month": month,
                "month_name": RU_MONTHS[month],
                "prev_year": prev_year,
                "prev_month": prev_month,
                "next_year": next_year,
                "next_month": next_month,
                "today": today,
                "upcoming": Event.objects.filter(start_at__gte=timezone.now()).order_by("start_at")[:10],
            }
        )
        return context


class EventCreateView(LoginRequiredMixin, CreateView):
    model = Event
    template_name = "dashboard/event/event_createview.html"
    form_class = EventForm
    success_url = reverse_lazy("dashboard:event_listview")

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class EventUpdateView(LoginRequiredMixin, OwnerQuerysetMixin, UpdateView):
    model = Event
    template_name = "dashboard/event/event_createview.html"
    form_class = EventForm
    success_url = reverse_lazy("dashboard:event_listview")
    pk_url_kwarg = "pk"
    owner_field = "author"


class EventDeleteView(LoginRequiredMixin, OwnerQuerysetMixin, DeleteView):
    model = Event
    template_name = "dashboard/event/event_confirm_delete.html"
    success_url = reverse_lazy("dashboard:event_listview")
    pk_url_kwarg = "pk"
    owner_field = "author"


class AnnouncementListView(LoginRequiredMixin, ListView):
    model = Announcement
    template_name = "dashboard/announcement/announcement_listview.html"
    context_object_name = "announcements"
    paginate_by = 15

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["read_ids"] = set(
            AnnouncementRead.objects.filter(user=self.request.user).values_list(
                "announcement_id", flat=True
            )
        )
        return context


class AnnouncementDetailView(LoginRequiredMixin, DetailView):
    model = Announcement
    template_name = "dashboard/announcement/announcement_detailview.html"
    context_object_name = "announcement"
    pk_url_kwarg = "pk"

    def get(self, request, *args, **kwargs):
        response = super().get(request, *args, **kwargs)
        AnnouncementRead.objects.get_or_create(
            announcement=self.object, user=request.user
        )
        return response


class AnnouncementCreateView(LoginRequiredMixin, CreateView):
    model = Announcement
    template_name = "dashboard/announcement/announcement_createview.html"
    form_class = AnnouncementForm
    success_url = reverse_lazy("dashboard:announcement_listview")

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class AnnouncementUpdateView(LoginRequiredMixin, OwnerQuerysetMixin, UpdateView):
    model = Announcement
    template_name = "dashboard/announcement/announcement_createview.html"
    form_class = AnnouncementForm
    success_url = reverse_lazy("dashboard:announcement_listview")
    pk_url_kwarg = "pk"
    owner_field = "author"


class AnnouncementDeleteView(LoginRequiredMixin, OwnerQuerysetMixin, DeleteView):
    model = Announcement
    template_name = "dashboard/announcement/announcement_confirm_delete.html"
    success_url = reverse_lazy("dashboard:announcement_listview")
    pk_url_kwarg = "pk"
    owner_field = "author"


@login_required
def announcement_mark_read(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)
    if request.method == "POST":
        AnnouncementRead.objects.get_or_create(
            announcement=announcement, user=request.user
        )
    next_url = (
        request.POST.get("next")
        or request.GET.get("next")
        or reverse_lazy("dashboard:announcement_listview")
    )
    return redirect(next_url)


@login_required
def announcement_mark_all_read(request):
    if request.method == "POST":
        unread = Announcement.objects.filter(is_published=True).exclude(
            id__in=AnnouncementRead.objects.filter(user=request.user).values_list(
                "announcement_id", flat=True
            )
        )
        AnnouncementRead.objects.bulk_create(
            [AnnouncementRead(announcement=a, user=request.user) for a in unread],
            ignore_conflicts=True,
        )
    next_url = request.POST.get("next") or "dashboard:index"
    return redirect(next_url)

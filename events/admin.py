from django.contrib import admin

from .models import Announcement, AnnouncementRead, Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ["start_at", "title", "location"]
    list_filter = ["start_at"]


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ["created_at", "title", "is_published", "author"]
    list_filter = ["is_published"]


@admin.register(AnnouncementRead)
class AnnouncementReadAdmin(admin.ModelAdmin):
    list_display = ["read_at", "announcement", "user"]

from django.contrib import admin

from .models import Vacancy


@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = [
        "position",
        "profsoyuz",
        "salary",
        "is_published",
        "published_date",
    ]
    list_filter = ["is_published", "profsoyuz"]
    search_fields = ["position", "requirements"]
    readonly_fields = ["published_date"]
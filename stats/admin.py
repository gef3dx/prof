from django.contrib import admin

from .models import Statistic


@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ["number", "title", "order", "is_active"]
    list_editable = ["order", "is_active"]
    list_filter = ["is_active"]
    ordering = ["order"]
from django.contrib import admin

from .models import NavItem


@admin.register(NavItem)
class NavItemAdmin(admin.ModelAdmin):
    list_display = ("title", "url", "order", "is_active")
    list_editable = ("order", "is_active")
    ordering = ("order",)

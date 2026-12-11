from django.contrib import admin

from .models import Appeal, JoinRequest

@admin.register(Appeal)
class AppealAdmin(admin.ModelAdmin):
    list_display = [
        "date_bid",
        "them",
        "name",
        "first_name",
        "phone",
        "email",
        "consent",
    ]


@admin.register(JoinRequest)
class JoinRequestAdmin(admin.ModelAdmin):
    list_display = [
        "date_bid",
        "first_name",
        "name",
        "position",
        "workplace",
        "phone",
        "email",
        "consent",
    ]

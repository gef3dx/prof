from django.urls import path

from .views import appeal_create, join_create

urlpatterns = [
    path("bid/", appeal_create, name="appeal_create"),
    path("join/", join_create, name="join_create"),
]

from django.urls import path

from .views import get_one_page

urlpatterns = [
    path("<slug:slug>.html", get_one_page, name="one_page"),
]

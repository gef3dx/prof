from django.urls import path

from .views import get_all_news, get_all_news_index, get_news_by_prof, get_one_news

urlpatterns = [
    path("", get_all_news_index, name="all_news_index"),
    path("news/", get_all_news, name="all_news"),
    path("news/<slug:slug>.html", get_one_news, name="one_news"),
    path("news/prof/<int:id>/", get_news_by_prof, name="prof_news"),
]

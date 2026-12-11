from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseRedirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.permissions import OwnerQuerysetMixin
from dashboard.forms import NewsForm
from news.models import News, NewsGallery


class NewsListView(LoginRequiredMixin, OwnerQuerysetMixin, ListView):
    model = News
    template_name = "dashboard/news/news_listview.html"
    context_object_name = "newses"
    paginate_by = 15
    owner_field = "category"


class NewsCreateView(LoginRequiredMixin, CreateView):
    model = News
    template_name = "dashboard/news/news_createview.html"
    form_class = NewsForm
    success_url = reverse_lazy("dashboard:news_listview")

    def form_valid(self, form):
        self.object = form.save(commit=False)
        self.object.category = self.request.user
        self.object.save()
        self._save_gallery()
        return HttpResponseRedirect(self.get_success_url())

    def _save_gallery(self):
        images = self.request.FILES.getlist("gallery")
        for img in images:
            NewsGallery.objects.create(news=self.object, image=img)


class NewsUpdateView(LoginRequiredMixin, OwnerQuerysetMixin, UpdateView):
    model = News
    template_name = "dashboard/news/news_createview.html"
    form_class = NewsForm
    success_url = reverse_lazy("dashboard:news_listview")
    pk_url_kwarg = "pk"
    owner_field = "category"

    def form_valid(self, form):
        self.object = form.save()
        self._save_gallery()
        return HttpResponseRedirect(self.get_success_url())

    def _save_gallery(self):
        images = self.request.FILES.getlist("gallery")
        for img in images:
            NewsGallery.objects.create(news=self.object, image=img)


class NewsDeleteView(LoginRequiredMixin, OwnerQuerysetMixin, DeleteView):
    model = News
    template_name = "dashboard/news/news_confirm_delete.html"
    success_url = reverse_lazy("dashboard:news_listview")
    pk_url_kwarg = "pk"
    owner_field = "category"

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseRedirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from dashboard.forms import PageForm
from pages.models import Page, PageFile


class PageListView(LoginRequiredMixin, ListView):
    model = Page
    template_name = "dashboard/page/page_listview.html"
    context_object_name = "pages"
    paginate_by = 15

    def get_queryset(self):
        return Page.objects.order_by("id")


class PageCreateView(LoginRequiredMixin, CreateView):
    model = Page
    template_name = "dashboard/page/page_createview.html"
    form_class = PageForm
    success_url = reverse_lazy("dashboard:page_listview")

    def form_valid(self, form):
        self.object = form.save()
        self._save_files()
        return HttpResponseRedirect(self.get_success_url())

    def _save_files(self):
        files = self.request.FILES.getlist("files")
        for f in files:
            PageFile.objects.create(page=self.object, file=f)


class PageUpdateView(LoginRequiredMixin, UpdateView):
    model = Page
    template_name = "dashboard/page/page_createview.html"
    form_class = PageForm
    success_url = reverse_lazy("dashboard:page_listview")
    pk_url_kwarg = "pk"

    def form_valid(self, form):
        self.object = form.save()
        self._save_files()
        return HttpResponseRedirect(self.get_success_url())

    def _save_files(self):
        files = self.request.FILES.getlist("files")
        for f in files:
            PageFile.objects.create(page=self.object, file=f)


class PageDeleteView(LoginRequiredMixin, DeleteView):
    model = Page
    template_name = "dashboard/page/page_confirm_delete.html"
    success_url = reverse_lazy("dashboard:page_listview")
    pk_url_kwarg = "pk"

from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from dashboard.forms import QuoteForm
from quotes.models import Quote


class QuoteListView(LoginRequiredMixin, ListView):
    model = Quote
    template_name = "dashboard/quote/quote_listview.html"
    context_object_name = "quotes"
    paginate_by = 15

    def get_queryset(self):
        return Quote.objects.order_by("order", "id")


class QuoteCreateView(LoginRequiredMixin, CreateView):
    model = Quote
    template_name = "dashboard/quote/quote_createview.html"
    form_class = QuoteForm
    success_url = reverse_lazy("dashboard:quote_listview")


class QuoteUpdateView(LoginRequiredMixin, UpdateView):
    model = Quote
    template_name = "dashboard/quote/quote_createview.html"
    form_class = QuoteForm
    success_url = reverse_lazy("dashboard:quote_listview")
    pk_url_kwarg = "pk"


class QuoteDeleteView(LoginRequiredMixin, DeleteView):
    model = Quote
    template_name = "dashboard/quote/quote_confirm_delete.html"
    success_url = reverse_lazy("dashboard:quote_listview")
    pk_url_kwarg = "pk"
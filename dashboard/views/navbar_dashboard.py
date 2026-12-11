from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from dashboard.forms import NavItemForm
from navbar.models import NavItem


class NavItemListView(LoginRequiredMixin, ListView):
    model = NavItem
    template_name = "dashboard/navbar/navbar_listview.html"
    context_object_name = "nav_items"
    paginate_by = 15

    def get_queryset(self):
        all_items = list(NavItem.objects.all())
        by_id = {i.id: i for i in all_items}
        self.depths = {}
        self.parent_paths = {}

        def depth_of(obj):
            if obj.id in self.depths:
                return self.depths[obj.id]
            parent = by_id.get(obj.parent_id)
            if parent is None:
                self.depths[obj.id] = 0
                self.parent_paths[obj.id] = ""
            else:
                self.depths[obj.id] = depth_of(parent) + 1
                self.parent_paths[obj.id] = (
                    f"{self.parent_paths[parent.id]} / {parent.title}"
                ).lstrip(" / ")
            return self.depths[obj.id]

        for item in all_items:
            depth_of(item)

        return NavItem.objects.all().order_by("order", "id")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        for item in context[self.context_object_name]:
            item.depth = self.depths.get(item.id, 0)
            item.parent_path = self.parent_paths.get(item.id, "")
        return context


class NavItemCreateView(LoginRequiredMixin, CreateView):
    model = NavItem
    template_name = "dashboard/navbar/navbar_createview.html"
    form_class = NavItemForm
    success_url = reverse_lazy("dashboard:navbar_listview")


class NavItemUpdateView(LoginRequiredMixin, UpdateView):
    model = NavItem
    template_name = "dashboard/navbar/navbar_createview.html"
    form_class = NavItemForm
    success_url = reverse_lazy("dashboard:navbar_listview")
    pk_url_kwarg = "pk"


class NavItemDeleteView(LoginRequiredMixin, DeleteView):
    model = NavItem
    template_name = "dashboard/navbar/navbar_confirm_delete.html"
    success_url = reverse_lazy("dashboard:navbar_listview")
    pk_url_kwarg = "pk"
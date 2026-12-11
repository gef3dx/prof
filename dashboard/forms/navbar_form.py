from django import forms

from core.mixins import StyledFormMixin
from navbar.models import NavItem


class NavItemForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = NavItem
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["parent"].required = False
        self.fields["parent"].empty_label = "— без родителя (верхний уровень) —"
        qs = NavItem.objects.filter(is_active=True)
        if self.instance and self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk).exclude(
                parent__in=self.instance.get_descendants()
            )
        self.fields["parent"].queryset = qs
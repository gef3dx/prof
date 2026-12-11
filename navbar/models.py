from django.db import models


class NavItem(models.Model):
    """Пункт меню"""

    title = models.CharField(verbose_name="Название пункта", max_length=100)
    url = models.CharField(
        verbose_name="Ссылка",
        max_length=250,
        help_text="Например: /news/ или https://example.com",
    )
    parent = models.ForeignKey(
        "self",
        verbose_name="Родительский пункт",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name="children",
        help_text="Оставьте пустым для пункта верхнего уровня",
    )
    order = models.PositiveIntegerField(verbose_name="Порядок", default=0)
    is_active = models.BooleanField(verbose_name="Отображать", default=True)

    def __str__(self):
        return self.title

    def get_descendants(self):
        descendants = []
        stack = list(self.children.all())
        while stack:
            node = stack.pop()
            descendants.append(node)
            stack.extend(node.children.all())
        return descendants

    class Meta:
        verbose_name = "Пункт меню"
        verbose_name_plural = "Пункты меню"
        ordering = ["order", "id"]

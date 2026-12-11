from .models import NavItem


def navbar_items(request):
    items = list(
        NavItem.objects.filter(is_active=True).order_by("order", "id")
    )
    by_id = {}
    roots = []
    for item in items:
        item.child_items = []
        by_id[item.id] = item
    for item in items:
        parent = by_id.get(item.parent_id)
        if parent is not None and parent is not item:
            parent.child_items.append(item)
        else:
            roots.append(item)
    return {"nav_items": roots}
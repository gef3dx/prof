from django.shortcuts import get_list_or_404, get_object_or_404, render

from .models import Page

# def get_pages(request):
#     return render(
#         request, template_name="news.html", context={"pages": get_list_or_404(Page)}
#     )


def get_one_page(request, slug):
    return render(
        request,
        template_name="page/one_page.html",
        context={
            "page": get_object_or_404(Page, slug=slug),
        },
    )

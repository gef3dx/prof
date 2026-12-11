from .models import Quote


def quotes_list(request):
    return {"quotes_list": Quote.objects.filter(is_active=True)}
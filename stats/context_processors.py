from .models import Statistic


def statistics_list(request):
    return {
        "statistics_list": Statistic.objects.filter(is_active=True)
    }
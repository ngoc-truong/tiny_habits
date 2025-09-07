from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views import generic

from .models import Aspiration


# Create your views here.
class IndexView(generic.ListView):
    template_name = "tinyhabits/index.html"
    context_object_name = "latest_aspirations"
    paginate_by = 1

    def get_queryset(self) -> list:
        """Get all aspirations.

        Returns:
            list: All Aspiration objects
        """
        return Aspiration.objects.all()


class DetailView(generic.DetailView):
    model = Aspiration
    template_name = "tinyhabits/detail.html"

# def index(request):
#     latest_aspirations = Aspiration.objects.all()
#     context = {"latest_aspirations": latest_aspirations}
#     return render(request, "tinyhabits/index.html", context)


# def detail(request, aspiration_id):
#     aspiration = get_object_or_404(Aspiration, pk=aspiration_id)
#     return render(request, "tinyhabits/detail.html", {"aspiration": aspiration})

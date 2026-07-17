from django.views.generic import *
from .models import Technique
from .forms import TechniqueForm


class HomePageView(TemplateView):
    template_name = "home.html"


class TechniqueListView(ListView):
    queryset = Technique.objects.all()
    template_name = "technique_list.html"
    context_object_name = "techniques"


class TechniqueDetailView(DetailView):
    queryset = Technique.objects.all()
    template_name = "technique_detail.html"
    context_object_name = "technique"


class TechniqueCreateView(CreateView):
    queryset = Technique.objects.all()
    form_class = TechniqueForm
    template_name = "technique_create.html"


class TechniqueUpdateView(UpdateView):
    queryset = Technique.objects.all()
    form_class = TechniqueForm
    template_name = "technique_update.html"
    context_object_name = "technique"


class TechniqueDeleteView(DeleteView):
    queryset = Technique.objects.all()
    template_name = "technique_delete.html"
    context_object_name = "technique"
from django.urls import reverse_lazy
from django.views.generic import TemplateView, FormView
from app.models import Service,Testimonials



class IndexView(TemplateView):
    template_name = 'index.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['service'] = Service.objects.all()
        context['testes'] = Testimonials.objects.all()
        return context
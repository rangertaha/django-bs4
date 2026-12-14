from django.contrib import messages
from django.core.paginator import Paginator
from django.views.generic.edit import FormView

from .forms import ContactForm


class FormPageView(FormView):
    template_name = "demo/form.html"
    form_class = ContactForm
    success_url = "/"
    layout = ""

    def form_valid(self, form):
        messages.success(self.request, "The form is valid.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        paginator = Paginator(range(500), 10)
        context["layout"] = self.layout
        context["page"] = paginator.get_page(self.request.GET.get("page"))
        return context

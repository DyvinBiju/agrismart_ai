from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView


class FertilizerIndexView(LoginRequiredMixin, TemplateView):
    """Landing view for hybrid ML and agronomic rule fertilizer advisor."""

    template_name = "fertilizer/index.html"


fertilizer_index_view = FertilizerIndexView.as_view()

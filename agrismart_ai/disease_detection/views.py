from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView


class DiseaseDetectionIndexView(LoginRequiredMixin, TemplateView):
    """Landing view for CNN leaf disease detection and Grad-CAM diagnostics."""

    template_name = "disease_detection/index.html"


disease_detection_index_view = DiseaseDetectionIndexView.as_view()

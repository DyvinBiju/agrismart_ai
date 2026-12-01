from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView


class CropRecommendationIndexView(LoginRequiredMixin, TemplateView):
    """Landing view for the explainable crop recommendation tool."""

    template_name = "crop_recommendation/index.html"


crop_recommendation_index_view = CropRecommendationIndexView.as_view()

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView


class YieldPredictionIndexView(LoginRequiredMixin, TemplateView):
    """Landing view for regression-based harvest and yield estimation."""

    template_name = "yield_prediction/index.html"


yield_prediction_index_view = YieldPredictionIndexView.as_view()

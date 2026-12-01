from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView


class DashboardIndexView(LoginRequiredMixin, TemplateView):
    """Main farmer and admin command center placeholder view."""

    template_name = "dashboard/index.html"


dashboard_index_view = DashboardIndexView.as_view()

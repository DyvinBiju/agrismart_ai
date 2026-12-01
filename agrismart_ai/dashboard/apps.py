from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class DashboardConfig(AppConfig):
    name = "agrismart_ai.dashboard"
    verbose_name = _("Dashboard")

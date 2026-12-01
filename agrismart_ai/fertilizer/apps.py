from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class FertilizerConfig(AppConfig):
    name = "agrismart_ai.fertilizer"
    verbose_name = _("Fertilizer Advisor")

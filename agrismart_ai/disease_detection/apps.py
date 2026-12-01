from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class DiseaseDetectionConfig(AppConfig):
    name = "agrismart_ai.disease_detection"
    verbose_name = _("Disease Detection")

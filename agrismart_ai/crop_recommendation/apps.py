from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class CropRecommendationConfig(AppConfig):
    name = "agrismart_ai.crop_recommendation"
    verbose_name = _("Crop Recommendation")

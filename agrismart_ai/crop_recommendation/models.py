from django.db import models
from django.utils.translation import gettext_lazy as _


class CropInfo(models.Model):
    """Agronomic reference guide for recommended crops."""

    name = models.CharField(_("Crop Name"), max_length=100, unique=True)
    scientific_name = models.CharField(
        _("Scientific Name"),
        max_length=150,
        blank=True,
    )
    ideal_n = models.FloatField(_("Ideal Nitrogen (N)"))
    ideal_p = models.FloatField(_("Ideal Phosphorus (P)"))
    ideal_k = models.FloatField(_("Ideal Potassium (K)"))
    ideal_ph_min = models.FloatField(_("Ideal pH (Min)"))
    ideal_ph_max = models.FloatField(_("Ideal pH (Max)"))
    season = models.CharField(_("Season"), max_length=100, blank=True)
    cultivation_guide = models.TextField(_("Cultivation Guide"), blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = _("Crop Info")
        verbose_name_plural = _("Crop Info")

    def __str__(self) -> str:
        return self.name

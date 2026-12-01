from django.db import models
from django.utils.translation import gettext_lazy as _


class PlantDiseaseInfo(models.Model):
    """Reference pathology, treatment, and prevention data for plant diseases."""

    crop_name = models.CharField(_("Crop Name"), max_length=100)
    disease_name = models.CharField(_("Disease Name"), max_length=150)
    symptoms = models.TextField(_("Symptoms"))
    organic_treatment = models.TextField(_("Organic Treatment"), blank=True)
    chemical_treatment = models.TextField(_("Chemical Treatment"), blank=True)
    prevention = models.TextField(_("Prevention"), blank=True)

    class Meta:
        ordering = ["crop_name", "disease_name"]
        constraints = [
            models.UniqueConstraint(
                fields=["crop_name", "disease_name"],
                name="unique_crop_disease",
            ),
        ]
        verbose_name = _("Plant Disease Info")
        verbose_name_plural = _("Plant Disease Info")

    def __str__(self) -> str:
        return f"{self.crop_name} - {self.disease_name}"

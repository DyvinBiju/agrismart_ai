from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _


class FarmingActivity(models.Model):
    """Owner-scoped log of a farmer's field operations and expenses."""

    class ActivityType(models.TextChoices):
        PLANTING = "planting", _("Planting")
        FERTILIZER = "fertilizer", _("Fertilizer")
        IRRIGATION = "irrigation", _("Irrigation")
        PESTICIDE = "pesticide", _("Pesticide")
        HARVEST = "harvest", _("Harvest")
        OTHER = "other", _("Other")

    farmer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="farming_activities",
        verbose_name=_("Farmer"),
    )
    crop_name = models.CharField(_("Crop Name"), max_length=100)
    activity_type = models.CharField(
        _("Activity Type"),
        max_length=30,
        choices=ActivityType.choices,
    )
    activity_date = models.DateField(_("Activity Date"))
    quantity_notes = models.CharField(
        _("Quantity / Dosage"),
        max_length=150,
        blank=True,
        help_text=_("e.g. 25 kg Urea or 450 kg harvest"),
    )
    cost_inr = models.DecimalField(
        _("Cost (INR)"),
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )
    notes = models.TextField(_("Notes"), blank=True)
    created_at = models.DateTimeField(_("Created At"), auto_now_add=True)

    class Meta:
        ordering = ["-activity_date", "-created_at"]
        verbose_name = _("Farming Activity")
        verbose_name_plural = _("Farming Activities")

    def __str__(self) -> str:
        return f"{self.farmer} - {self.get_activity_type_display()} ({self.crop_name})"

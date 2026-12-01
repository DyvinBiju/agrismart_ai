from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import CharField
from django.urls import reverse
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    """
    Default custom user model for AgriSmart AI.
    If adding fields that need to be filled at user signup,
    check forms.SignupForm and forms.SocialSignupForms accordingly.
    """

    class Role(models.TextChoices):
        FARMER = "farmer", _("Farmer")
        ADMIN = "admin", _("Admin")

    # First and last name do not cover name patterns around the globe
    name = CharField(_("Name of User"), blank=True, max_length=255)
    role = CharField(
        _("Role"),
        max_length=20,
        choices=Role.choices,
        default=Role.FARMER,
    )
    first_name = None  # type: ignore[assignment]
    last_name = None  # type: ignore[assignment]

    def get_absolute_url(self) -> str:
        """Get URL for user's detail view.

        Returns:
            str: URL for user detail.

        """
        return reverse("users:detail", kwargs={"username": self.username})


class FarmerProfile(models.Model):
    """Agronomic and location profile linked one-to-one with a User."""

    class District(models.TextChoices):
        THIRUVANANTHAPURAM = "thiruvananthapuram", _("Thiruvananthapuram")
        KOLLAM = "kollam", _("Kollam")
        PATHANAMTHITTA = "pathanamthitta", _("Pathanamthitta")
        ALAPPUZHA = "alappuzha", _("Alappuzha")
        KOTTAYAM = "kottayam", _("Kottayam")
        IDUKKI = "idukki", _("Idukki")
        ERNAKULAM = "ernakulam", _("Ernakulam")
        THRISSUR = "thrissur", _("Thrissur")
        PALAKKAD = "palakkad", _("Palakkad")
        MALAPPURAM = "malappuram", _("Malappuram")
        KOZHIKODE = "kozhikode", _("Kozhikode")
        WAYANAD = "wayanad", _("Wayanad")
        KANNUR = "kannur", _("Kannur")
        KASARAGOD = "kasaragod", _("Kasaragod")
        OTHER = "other", _("Other")

    class SoilType(models.TextChoices):
        ALLUVIAL = "alluvial", _("Alluvial")
        LATERITE = "laterite", _("Laterite")
        RED = "red", _("Red")
        BLACK = "black", _("Black")
        FOREST_LOAM = "forest_loam", _("Forest Loam")
        SANDY = "sandy", _("Sandy")

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="farmer_profile",
        verbose_name=_("User"),
    )
    phone = models.CharField(_("Phone Number"), max_length=20, blank=True)
    district = models.CharField(
        _("District"),
        max_length=50,
        choices=District.choices,
        blank=True,
    )
    land_area_acres = models.DecimalField(
        _("Land Area (Acres)"),
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
    )
    soil_type = models.CharField(
        _("Soil Type"),
        max_length=30,
        choices=SoilType.choices,
        blank=True,
    )
    primary_crop = models.CharField(_("Primary Crop"), max_length=100, blank=True)
    updated_at = models.DateTimeField(_("Updated At"), auto_now=True)

    class Meta:
        verbose_name = _("Farmer Profile")
        verbose_name_plural = _("Farmer Profiles")

    def __str__(self) -> str:
        return f"{self.user.username} Profile"

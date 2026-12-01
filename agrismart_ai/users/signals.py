from __future__ import annotations

from typing import Any

from django.db.models.signals import post_save
from django.dispatch import receiver

from agrismart_ai.users.models import FarmerProfile
from agrismart_ai.users.models import User


@receiver(post_save, sender=User)
def create_farmer_profile(
    sender: type[User],
    instance: User,
    *,
    created: bool,
    **kwargs: Any,
) -> None:
    """Automatically create a FarmerProfile whenever a new User is created."""
    if created:
        FarmerProfile.objects.get_or_create(user=instance)

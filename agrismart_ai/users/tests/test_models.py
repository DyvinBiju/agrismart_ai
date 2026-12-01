from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from agrismart_ai.users.models import FarmerProfile
from agrismart_ai.users.models import User

if TYPE_CHECKING:
    import pytest


def test_user_get_absolute_url(user: User):
    assert user.get_absolute_url() == f"/users/{user.username}/"


def test_user_default_role_is_farmer(user: User):
    assert user.role == User.Role.FARMER


def test_farmer_profile_auto_created_on_user_save(db: pytest.FixtureRequest):
    new_user = User.objects.create_user(username="kisan_test")
    assert hasattr(new_user, "farmer_profile")
    profile = FarmerProfile.objects.get(user=new_user)
    assert str(profile) == "kisan_test Profile"

    profile.district = FarmerProfile.District.THRISSUR
    profile.soil_type = FarmerProfile.SoilType.LATERITE
    profile.land_area_acres = Decimal("3.50")
    profile.primary_crop = "Paddy"
    profile.save()
    profile.refresh_from_db()
    assert profile.district == FarmerProfile.District.THRISSUR
    assert profile.land_area_acres == Decimal("3.50")

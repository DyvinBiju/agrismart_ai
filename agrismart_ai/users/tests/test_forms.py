"""Module for all Form Tests."""

from __future__ import annotations

from typing import TYPE_CHECKING

from django.utils.translation import gettext_lazy as _

from agrismart_ai.users.forms import FarmerProfileForm
from agrismart_ai.users.forms import UserAdminCreationForm
from agrismart_ai.users.models import FarmerProfile

if TYPE_CHECKING:
    from agrismart_ai.users.models import User


class TestUserAdminCreationForm:
    """
    Test class for all tests related to the UserAdminCreationForm
    """

    def test_username_validation_error_msg(self, user: User):
        """
        Tests UserAdminCreation Form's unique validator functions correctly by testing:
            1) A new user with an existing username cannot be added.
            2) Only 1 error is raised by the UserCreation Form
            3) The desired error message is raised
        """

        # The user already exists,
        # hence cannot be created.
        form = UserAdminCreationForm(
            {
                "username": user.username,
                "password1": user.password,
                "password2": user.password,
            },
        )

        assert not form.is_valid()
        assert len(form.errors) == 1
        assert "username" in form.errors
        assert form.errors["username"][0] == _("This username has already been taken.")


class TestFarmerProfileForm:
    def test_valid_farmer_profile_form(self, user: User):
        form = FarmerProfileForm(
            data={
                "phone": "+91 9876543210",
                "district": FarmerProfile.District.ERNAKULAM,
                "land_area_acres": "4.25",
                "soil_type": FarmerProfile.SoilType.ALLUVIAL,
                "primary_crop": "Coconut",
            },
            instance=user.farmer_profile,
        )
        assert form.is_valid()
        profile = form.save()
        assert profile.district == FarmerProfile.District.ERNAKULAM
        assert profile.soil_type == FarmerProfile.SoilType.ALLUVIAL
        assert profile.primary_crop == "Coconut"

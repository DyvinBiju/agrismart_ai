from typing import Any

from allauth.account.forms import SignupForm
from allauth.socialaccount.forms import SignupForm as SocialSignupForm
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Column
from crispy_forms.layout import Layout
from crispy_forms.layout import Row
from django import forms
from django.contrib.auth import forms as admin_forms
from django.utils.translation import gettext_lazy as _

from .models import FarmerProfile
from .models import User


class UserAdminChangeForm(admin_forms.UserChangeForm):
    class Meta(admin_forms.UserChangeForm.Meta):
        model = User


class UserAdminCreationForm(admin_forms.AdminUserCreationForm):
    """
    Form for User Creation in the Admin Area.
    To change user signup, see UserSignupForm and UserSocialSignupForm.
    """

    class Meta(admin_forms.UserCreationForm.Meta):
        model = User
        error_messages = {
            "username": {"unique": _("This username has already been taken.")},
        }


class UserSignupForm(SignupForm):
    """
    Form that will be rendered on a user sign up section/screen.
    Default fields will be added automatically.
    Check UserSocialSignupForm for accounts created from social.
    """


class UserSocialSignupForm(SocialSignupForm):
    """
    Renders the form when user has signed up using social accounts.
    Default fields will be added automatically.
    See UserSignupForm otherwise.
    """


class UserUpdateForm(forms.ModelForm):
    """Form for updating basic user account display name."""

    class Meta:
        model = User
        fields = ["name"]

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_tag = False


class FarmerProfileForm(forms.ModelForm):
    """Crispy Bootstrap 5 form for updating a farmer's agronomic profile."""

    class Meta:
        model = FarmerProfile
        fields = [
            "phone",
            "district",
            "land_area_acres",
            "soil_type",
            "primary_crop",
        ]
        widgets = {
            "phone": forms.TextInput(attrs={"placeholder": _("e.g. +91 9876543210")}),
            "land_area_acres": forms.NumberInput(
                attrs={"step": "0.01", "min": "0", "placeholder": _("e.g. 2.50")},
            ),
            "primary_crop": forms.TextInput(
                attrs={"placeholder": _("e.g. Paddy, Coconut, Pepper")},
            ),
        }

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_tag = False
        self.helper.layout = Layout(
            Row(
                Column("phone", css_class="col-md-6 mb-3"),
                Column("district", css_class="col-md-6 mb-3"),
            ),
            Row(
                Column("land_area_acres", css_class="col-md-4 mb-3"),
                Column("soil_type", css_class="col-md-4 mb-3"),
                Column("primary_crop", css_class="col-md-4 mb-3"),
            ),
        )

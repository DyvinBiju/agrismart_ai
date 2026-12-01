from __future__ import annotations

from datetime import date
from decimal import Decimal
from http import HTTPStatus
from typing import TYPE_CHECKING

import pytest
from django.conf import settings
from django.core.cache import cache
from django.urls import reverse

from agrismart_ai.dashboard.models import FarmingActivity
from agrismart_ai.users.models import FarmerProfile
from agrismart_ai.users.tests.factories import UserFactory

if TYPE_CHECKING:
    from django.test import Client

    from agrismart_ai.users.models import User

pytestmark = pytest.mark.django_db


def test_dashboard_index_redirects_anonymous(client: Client):
    url = reverse("dashboard:index")
    response = client.get(url)
    assert response.status_code == HTTPStatus.FOUND
    assert response["Location"] == f"{reverse(settings.LOGIN_URL)}?next={url}"


def test_dashboard_index_authenticated_shows_profile_weather_and_activities(
    client: Client,
    user: User,
    settings,
):
    cache.clear()
    settings.OPENWEATHER_API_KEY = ""
    profile = user.farmer_profile
    profile.district = FarmerProfile.District.WAYANAD
    profile.soil_type = FarmerProfile.SoilType.FOREST_LOAM
    profile.land_area_acres = Decimal("3.25")
    profile.primary_crop = "Pepper"
    profile.save()

    FarmingActivity.objects.create(
        farmer=user,
        crop_name="Pepper",
        activity_type=FarmingActivity.ActivityType.IRRIGATION,
        activity_date=date(2026, 11, 20),
        quantity_notes="Drip 2 hrs",
        cost_inr=Decimal("350.00"),
    )

    client.force_login(user)
    response = client.get(reverse("dashboard:index"))
    assert response.status_code == HTTPStatus.OK
    content = response.content.decode()
    assert "Wayanad" in content
    assert "Forest Loam" in content
    assert "Pepper" in content
    assert "Drip 2 hrs" in content


def test_farming_activity_crud_owner_scoped(client: Client, user: User):
    other_user = UserFactory.create()
    other_activity = FarmingActivity.objects.create(
        farmer=other_user,
        crop_name="Coconut",
        activity_type=FarmingActivity.ActivityType.HARVEST,
        activity_date=date(2026, 11, 10),
    )

    client.force_login(user)

    # Create
    create_response = client.post(
        reverse("dashboard:activity-create"),
        data={
            "crop_name": "Paddy",
            "activity_type": FarmingActivity.ActivityType.FERTILIZER,
            "activity_date": "2026-11-25",
            "quantity_notes": "25 kg Urea",
            "cost_inr": "800.00",
            "notes": "Basal dose",
        },
    )
    assert create_response.status_code == HTTPStatus.FOUND
    assert create_response["Location"] == reverse("dashboard:index")

    activity = FarmingActivity.objects.get(farmer=user, crop_name="Paddy")
    assert activity.quantity_notes == "25 kg Urea"

    # Update own activity
    update_response = client.post(
        reverse("dashboard:activity-update", kwargs={"pk": activity.pk}),
        data={
            "crop_name": "Paddy",
            "activity_type": FarmingActivity.ActivityType.FERTILIZER,
            "activity_date": "2026-11-26",
            "quantity_notes": "30 kg Urea",
            "cost_inr": "950.00",
            "notes": "Updated dose",
        },
    )
    assert update_response.status_code == HTTPStatus.FOUND
    activity.refresh_from_db()
    assert activity.quantity_notes == "30 kg Urea"
    assert activity.cost_inr == Decimal("950.00")

    # Cannot edit or delete another user's activity
    assert (
        client.get(
            reverse("dashboard:activity-update", kwargs={"pk": other_activity.pk}),
        ).status_code
        == HTTPStatus.NOT_FOUND
    )
    assert (
        client.post(
            reverse("dashboard:activity-delete", kwargs={"pk": other_activity.pk}),
        ).status_code
        == HTTPStatus.NOT_FOUND
    )

    # Delete own activity
    delete_response = client.post(
        reverse("dashboard:activity-delete", kwargs={"pk": activity.pk}),
    )
    assert delete_response.status_code == HTTPStatus.FOUND
    assert not FarmingActivity.objects.filter(pk=activity.pk).exists()


@pytest.mark.parametrize(
    "url_name",
    [
        "home",
        "about",
        "account_login",
        "account_signup",
    ],
)
def test_public_and_auth_pages_render(client: Client, url_name: str):
    response = client.get(reverse(url_name))
    assert response.status_code == HTTPStatus.OK

from __future__ import annotations

from http import HTTPStatus

import pytest
from django.urls import reverse

from agrismart_ai.crop_recommendation.models import CropInfo

pytestmark = pytest.mark.django_db


def test_crop_info_model_and_admin(admin_client):
    crop = CropInfo.objects.create(
        name="Rice",
        scientific_name="Oryza sativa",
        ideal_n=80.0,
        ideal_p=40.0,
        ideal_k=40.0,
        ideal_ph_min=5.5,
        ideal_ph_max=7.0,
        season="Kharif / Virippu",
        cultivation_guide="Maintain standing water during vegetative growth.",
    )
    assert str(crop) == "Rice"
    url = reverse("admin:crop_recommendation_cropinfo_changelist")
    response = admin_client.get(url)
    assert response.status_code == HTTPStatus.OK
    assert "Rice" in response.content.decode()

from __future__ import annotations

from http import HTTPStatus

import pytest
from django.urls import reverse

from agrismart_ai.disease_detection.models import PlantDiseaseInfo

pytestmark = pytest.mark.django_db


def test_plant_disease_info_model_and_admin(admin_client):
    disease = PlantDiseaseInfo.objects.create(
        crop_name="Rice",
        disease_name="Leaf Blast",
        symptoms="Spindle-shaped gray spots on leaves.",
        organic_treatment="Apply Pseudomonas fluorescens spray.",
        chemical_treatment="Tricyclazole 75 WP as per label.",
        prevention="Avoid excess nitrogen and use resistant varieties.",
    )
    assert str(disease) == "Rice - Leaf Blast"
    url = reverse("admin:disease_detection_plantdiseaseinfo_changelist")
    response = admin_client.get(url)
    assert response.status_code == HTTPStatus.OK
    assert "Leaf Blast" in response.content.decode()

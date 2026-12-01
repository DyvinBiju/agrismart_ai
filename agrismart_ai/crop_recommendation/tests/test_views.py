from __future__ import annotations

from http import HTTPStatus
from typing import TYPE_CHECKING

import pytest
from django.conf import settings
from django.urls import reverse

if TYPE_CHECKING:
    from django.test import Client

    from agrismart_ai.users.models import User

pytestmark = pytest.mark.django_db


def test_crop_recommendation_index_redirects_anonymous(client: Client):
    url = reverse("crop_recommendation:index")
    response = client.get(url)
    assert response.status_code == HTTPStatus.FOUND
    assert response["Location"] == f"{reverse(settings.LOGIN_URL)}?next={url}"


def test_crop_recommendation_index_authenticated(client: Client, user: User):
    client.force_login(user)
    response = client.get(reverse("crop_recommendation:index"))
    assert response.status_code == HTTPStatus.OK

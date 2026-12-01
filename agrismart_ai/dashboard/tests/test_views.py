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


def test_dashboard_index_redirects_anonymous(client: Client):
    url = reverse("dashboard:index")
    response = client.get(url)
    assert response.status_code == HTTPStatus.FOUND
    assert response["Location"] == f"{reverse(settings.LOGIN_URL)}?next={url}"


def test_dashboard_index_authenticated(client: Client, user: User):
    client.force_login(user)
    response = client.get(reverse("dashboard:index"))
    assert response.status_code == HTTPStatus.OK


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

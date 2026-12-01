from __future__ import annotations

import json
import urllib.error
from io import BytesIO
from typing import TYPE_CHECKING
from typing import Self
from unittest.mock import patch

from django.core.cache import cache

from agrismart_ai.dashboard.services import get_district_weather

if TYPE_CHECKING:
    from collections.abc import Mapping

EXPECTED_TEMP_C = 31.4
EXPECTED_HUMIDITY = 74
EXPECTED_RAIN_MM = 1.5


class _FakeResponse:
    def __init__(self, payload: Mapping[str, object]) -> None:
        self._buf = BytesIO(json.dumps(payload).encode("utf-8"))

    def read(self) -> bytes:
        return self._buf.read()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *args: object) -> None:
        return None


def test_get_district_weather_fallback_without_api_key(settings):
    cache.clear()
    settings.OPENWEATHER_API_KEY = ""
    weather = get_district_weather("idukki")
    assert weather["district_name"] == "Idukki"
    assert weather["is_live"] is False
    assert weather["temperature_c"] > 0
    assert weather["humidity"] > 0
    assert weather["advisory"]


def test_get_district_weather_unknown_district_uses_default(settings):
    cache.clear()
    settings.OPENWEATHER_API_KEY = ""
    weather = get_district_weather("unknown_district")
    assert weather["district_name"] == "Kottayam"
    assert weather["is_live"] is False


def test_get_district_weather_live_api_success(settings):
    cache.clear()
    settings.OPENWEATHER_API_KEY = "test-api-key"
    fake_payload = {
        "main": {"temp": EXPECTED_TEMP_C, "humidity": EXPECTED_HUMIDITY},
        "rain": {"1h": EXPECTED_RAIN_MM},
        "weather": [{"description": "light rain"}],
    }
    with patch(
        "agrismart_ai.dashboard.services.urllib.request.urlopen",
        return_value=_FakeResponse(fake_payload),
    ):
        weather = get_district_weather("thrissur")

    assert weather["is_live"] is True
    assert weather["district_name"] == "Thrissur"
    assert weather["temperature_c"] == EXPECTED_TEMP_C
    assert weather["humidity"] == EXPECTED_HUMIDITY
    assert weather["rainfall_mm"] == EXPECTED_RAIN_MM
    assert weather["condition"] == "Light Rain"


def test_get_district_weather_api_error_falls_back(settings):
    cache.clear()
    settings.OPENWEATHER_API_KEY = "test-api-key"
    with patch(
        "agrismart_ai.dashboard.services.urllib.request.urlopen",
        side_effect=urllib.error.URLError("network down"),
    ):
        weather = get_district_weather("palakkad")

    assert weather["is_live"] is False
    assert weather["district_name"] == "Palakkad"

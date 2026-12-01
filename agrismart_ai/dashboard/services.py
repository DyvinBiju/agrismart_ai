from __future__ import annotations

import json
import logging
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import TypedDict

from django.conf import settings
from django.core.cache import cache

logger = logging.getLogger(__name__)

WEATHER_CACHE_TTL_SECONDS = 900
OPENWEATHER_ENDPOINT = "https://api.openweathermap.org/data/2.5/weather"
HTTP_TIMEOUT_SECONDS = 5


class WeatherData(TypedDict):
    """Structured weather payload consumed by the dashboard and AI predictors."""

    district_key: str
    district_name: str
    temperature_c: float
    humidity: int
    rainfall_mm: float
    condition: str
    advisory: str
    is_live: bool


@dataclass(frozen=True)
class DistrictWeatherConfig:
    display_name: str
    lat: float
    lon: float
    fallback_temp_c: float
    fallback_humidity: int
    fallback_rainfall_mm: float
    fallback_condition: str


KERALA_DISTRICT_WEATHER: dict[str, DistrictWeatherConfig] = {
    "thiruvananthapuram": DistrictWeatherConfig(
        "Thiruvananthapuram",
        8.5241,
        76.9366,
        30.2,
        78,
        3.4,
        "Partly Cloudy",
    ),
    "kollam": DistrictWeatherConfig(
        "Kollam",
        8.8932,
        76.6141,
        29.8,
        80,
        4.1,
        "Humid Breeze",
    ),
    "pathanamthitta": DistrictWeatherConfig(
        "Pathanamthitta",
        9.2648,
        76.7870,
        28.4,
        82,
        5.8,
        "Light Showers",
    ),
    "alappuzha": DistrictWeatherConfig(
        "Alappuzha",
        9.4981,
        76.3388,
        30.0,
        84,
        4.6,
        "Coastal Clouds",
    ),
    "kottayam": DistrictWeatherConfig(
        "Kottayam",
        9.5916,
        76.5222,
        28.9,
        81,
        5.2,
        "Scattered Clouds",
    ),
    "idukki": DistrictWeatherConfig(
        "Idukki",
        9.9189,
        77.1025,
        22.5,
        86,
        8.5,
        "Misty Rain",
    ),
    "ernakulam": DistrictWeatherConfig(
        "Ernakulam",
        9.9816,
        76.2999,
        29.6,
        79,
        4.0,
        "Warm & Humid",
    ),
    "thrissur": DistrictWeatherConfig(
        "Thrissur",
        10.5276,
        76.2144,
        30.4,
        76,
        3.2,
        "Partly Cloudy",
    ),
    "palakkad": DistrictWeatherConfig(
        "Palakkad",
        10.7867,
        76.6548,
        32.5,
        64,
        1.2,
        "Clear & Warm",
    ),
    "malappuram": DistrictWeatherConfig(
        "Malappuram",
        11.0510,
        76.0711,
        29.5,
        77,
        3.8,
        "Scattered Clouds",
    ),
    "kozhikode": DistrictWeatherConfig(
        "Kozhikode",
        11.2588,
        75.7804,
        29.7,
        80,
        4.4,
        "Coastal Breeze",
    ),
    "wayanad": DistrictWeatherConfig(
        "Wayanad",
        11.6854,
        76.1320,
        23.4,
        85,
        7.6,
        "Cool & Misty",
    ),
    "kannur": DistrictWeatherConfig(
        "Kannur",
        11.8745,
        75.3704,
        29.9,
        79,
        4.0,
        "Partly Cloudy",
    ),
    "kasaragod": DistrictWeatherConfig(
        "Kasaragod",
        12.4996,
        74.9869,
        29.4,
        81,
        4.8,
        "Light Clouds",
    ),
}

DEFAULT_DISTRICT_KEY = "kottayam"


def _build_advisory(temperature_c: float, humidity: int, rainfall_mm: float) -> str:
    """Return a concise agronomic recommendation from current weather metrics."""
    rain_threshold_mm = 5.0
    high_humidity_pct = 82
    heat_threshold_c = 32.0
    if rainfall_mm >= rain_threshold_mm:
        return (
            "Moderate rainfall expected: ensure field drainage and defer "
            "foliar spraying."
        )
    if humidity >= high_humidity_pct:
        return (
            "High humidity detected: monitor leaves closely for fungal blight and rust."
        )
    if temperature_c >= heat_threshold_c:
        return (
            "Warm conditions ahead: schedule irrigation early morning or "
            "evening to curb evaporation."
        )
    return (
        "Favorable field conditions for routine intercultural operations "
        "and nutrient application."
    )


def _fallback_weather(district_key: str, cfg: DistrictWeatherConfig) -> WeatherData:
    return WeatherData(
        district_key=district_key,
        district_name=cfg.display_name,
        temperature_c=cfg.fallback_temp_c,
        humidity=cfg.fallback_humidity,
        rainfall_mm=cfg.fallback_rainfall_mm,
        condition=cfg.fallback_condition,
        advisory=_build_advisory(
            cfg.fallback_temp_c,
            cfg.fallback_humidity,
            cfg.fallback_rainfall_mm,
        ),
        is_live=False,
    )


def get_district_weather(district: str) -> WeatherData:
    """Fetch live OpenWeatherMap metrics for a Kerala district with fallback."""
    normalized = (district or "").strip().lower()
    district_key = (
        normalized if normalized in KERALA_DISTRICT_WEATHER else DEFAULT_DISTRICT_KEY
    )
    cfg = KERALA_DISTRICT_WEATHER[district_key]

    cache_key = f"agrismart_weather_{district_key}"
    cached: WeatherData | None = cache.get(cache_key)
    if cached is not None:
        return cached

    api_key = getattr(settings, "OPENWEATHER_API_KEY", "") or ""
    if not api_key:
        data = _fallback_weather(district_key, cfg)
        cache.set(cache_key, data, WEATHER_CACHE_TTL_SECONDS)
        return data

    query = urllib.parse.urlencode(
        {
            "lat": cfg.lat,
            "lon": cfg.lon,
            "appid": api_key,
            "units": "metric",
        },
    )
    url = f"{OPENWEATHER_ENDPOINT}?{query}"

    try:
        request = urllib.request.Request(url, method="GET")  # noqa: S310
        with urllib.request.urlopen(request, timeout=HTTP_TIMEOUT_SECONDS) as response:  # noqa: S310
            payload = json.loads(response.read().decode("utf-8"))

        main_data = payload["main"]
        temperature_c = round(float(main_data["temp"]), 1)
        humidity = int(main_data["humidity"])
        rain_block = payload.get("rain", {})
        rainfall_mm = round(
            float(rain_block.get("1h", rain_block.get("3h", 0.0))),
            1,
        )
        weather_items = payload.get("weather", [])
        condition = (
            str(weather_items[0].get("description", "Clear")).title()
            if weather_items
            else "Clear"
        )
        data = WeatherData(
            district_key=district_key,
            district_name=cfg.display_name,
            temperature_c=temperature_c,
            humidity=humidity,
            rainfall_mm=rainfall_mm,
            condition=condition,
            advisory=_build_advisory(temperature_c, humidity, rainfall_mm),
            is_live=True,
        )
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as exc:
        logger.warning(
            "OpenWeatherMap request failed for district=%s: %s",
            district_key,
            exc,
        )
        data = _fallback_weather(district_key, cfg)

    cache.set(cache_key, data, WEATHER_CACHE_TTL_SECONDS)
    return data

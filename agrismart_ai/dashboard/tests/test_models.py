from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

import pytest

from agrismart_ai.dashboard.models import FarmingActivity

if TYPE_CHECKING:
    from agrismart_ai.users.models import User

pytestmark = pytest.mark.django_db


def test_farming_activity_str_and_ordering(user: User):
    older = FarmingActivity.objects.create(
        farmer=user,
        crop_name="Paddy",
        activity_type=FarmingActivity.ActivityType.PLANTING,
        activity_date=date(2026, 10, 1),
        quantity_notes="20 kg seed",
        cost_inr=Decimal("1500.00"),
    )
    newer = FarmingActivity.objects.create(
        farmer=user,
        crop_name="Banana",
        activity_type=FarmingActivity.ActivityType.FERTILIZER,
        activity_date=date(2026, 11, 15),
        quantity_notes="15 kg NPK",
    )
    assert str(newer) == f"{user} - Fertilizer (Banana)"
    activities = list(FarmingActivity.objects.filter(farmer=user))
    assert activities == [newer, older]

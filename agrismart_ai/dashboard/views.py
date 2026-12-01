from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING
from typing import Any

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Sum
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _
from django.views.generic import CreateView
from django.views.generic import DeleteView
from django.views.generic import TemplateView
from django.views.generic import UpdateView

from agrismart_ai.users.models import FarmerProfile

from .forms import FarmingActivityForm
from .models import FarmingActivity
from .services import get_district_weather

if TYPE_CHECKING:
    from django.db.models import QuerySet
    from django.forms import ModelForm
    from django.http import HttpResponse

RECENT_ACTIVITY_LIMIT = 10


class DashboardIndexView(LoginRequiredMixin, TemplateView):
    """Personalized farmer command center with profile, weather, AI tools, and logs."""

    template_name = "dashboard/index.html"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        assert self.request.user.is_authenticated
        profile, _ = FarmerProfile.objects.get_or_create(user=self.request.user)
        activities = FarmingActivity.objects.filter(farmer=self.request.user)
        total_cost = activities.aggregate(total=Sum("cost_inr"))["total"]
        context.update(
            {
                "farmer_profile": profile,
                "weather": get_district_weather(profile.district),
                "recent_activities": activities[:RECENT_ACTIVITY_LIMIT],
                "total_activities": activities.count(),
                "total_cost_inr": (
                    total_cost if total_cost is not None else Decimal("0.00")
                ),
                "activity_form": FarmingActivityForm(
                    initial={"crop_name": profile.primary_crop},
                ),
            },
        )
        return context


dashboard_index_view = DashboardIndexView.as_view()


class FarmingActivityCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    """Create a new FarmingActivity owned by the logged-in farmer."""

    model = FarmingActivity
    form_class = FarmingActivityForm
    template_name = "dashboard/activity_form.html"
    success_url = reverse_lazy("dashboard:index")
    success_message = _("Farming activity logged successfully.")

    def form_valid(self, form: ModelForm[Any]) -> HttpResponse:
        assert self.request.user.is_authenticated
        form.instance.farmer = self.request.user
        return super().form_valid(form)


activity_create_view = FarmingActivityCreateView.as_view()


class FarmingActivityUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    """Edit an existing FarmingActivity scoped to the logged-in farmer."""

    model = FarmingActivity
    form_class = FarmingActivityForm
    template_name = "dashboard/activity_form.html"
    success_url = reverse_lazy("dashboard:index")
    success_message = _("Farming activity updated successfully.")

    def get_queryset(self) -> QuerySet[FarmingActivity]:
        assert self.request.user.is_authenticated
        return FarmingActivity.objects.filter(farmer=self.request.user)


activity_update_view = FarmingActivityUpdateView.as_view()


class FarmingActivityDeleteView(LoginRequiredMixin, SuccessMessageMixin, DeleteView):
    """Delete an existing FarmingActivity scoped to the logged-in farmer."""

    model = FarmingActivity
    template_name = "dashboard/activity_confirm_delete.html"
    success_url = reverse_lazy("dashboard:index")
    success_message = _("Farming activity deleted.")

    def get_queryset(self) -> QuerySet[FarmingActivity]:
        assert self.request.user.is_authenticated
        return FarmingActivity.objects.filter(farmer=self.request.user)


activity_delete_view = FarmingActivityDeleteView.as_view()

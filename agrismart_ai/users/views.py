from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.views.generic import DetailView
from django.views.generic import RedirectView
from django.views.generic import UpdateView

from agrismart_ai.users.forms import FarmerProfileForm
from agrismart_ai.users.forms import UserUpdateForm
from agrismart_ai.users.models import FarmerProfile
from agrismart_ai.users.models import User

if TYPE_CHECKING:
    from django.db.models import QuerySet
    from django.http import HttpRequest
    from django.http import HttpResponse


class UserDetailView(LoginRequiredMixin, DetailView):
    model = User
    slug_field = "username"
    slug_url_kwarg = "username"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        profile, _ = FarmerProfile.objects.get_or_create(user=self.object)
        context["farmer_profile"] = profile
        return context


user_detail_view = UserDetailView.as_view()


class UserUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = User
    form_class = UserUpdateForm
    success_message = _("Information successfully updated")

    def get_success_url(self) -> str:
        assert self.request.user.is_authenticated  # type guard
        return self.request.user.get_absolute_url()

    def get_object(self, queryset: QuerySet | None = None) -> User:
        assert self.request.user.is_authenticated  # type guard
        return self.request.user

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        assert self.request.user.is_authenticated
        if "profile_form" not in context:
            profile, _ = FarmerProfile.objects.get_or_create(user=self.request.user)
            context["profile_form"] = FarmerProfileForm(instance=profile)
        return context

    def post(
        self,
        request: HttpRequest,
        *args: Any,
        **kwargs: Any,
    ) -> HttpResponse:
        self.object = self.get_object()
        form = self.get_form()
        profile, _ = FarmerProfile.objects.get_or_create(user=self.object)
        profile_form = FarmerProfileForm(request.POST, instance=profile)
        if form.is_valid() and profile_form.is_valid():
            profile_form.save()
            return self.form_valid(form)
        return self.render_to_response(
            self.get_context_data(form=form, profile_form=profile_form),
        )


user_update_view = UserUpdateView.as_view()


class UserRedirectView(LoginRequiredMixin, RedirectView):
    permanent = False

    def get_redirect_url(self) -> str:
        return reverse("users:detail", kwargs={"username": self.request.user.username})


user_redirect_view = UserRedirectView.as_view()

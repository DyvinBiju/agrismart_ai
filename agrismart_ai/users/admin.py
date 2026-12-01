from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any

from allauth.account.decorators import secure_admin_login
from django.conf import settings
from django.contrib import admin
from django.contrib.auth import admin as auth_admin
from django.utils.translation import gettext_lazy as _

from .forms import UserAdminChangeForm
from .forms import UserAdminCreationForm
from .models import FarmerProfile
from .models import User

if TYPE_CHECKING:
    from django.contrib.admin.options import InlineModelAdmin
    from django.http import HttpRequest

if settings.DJANGO_ADMIN_FORCE_ALLAUTH:
    # Force the `admin` sign in process to go through the `django-allauth` workflow:
    # https://docs.allauth.org/en/latest/common/admin.html#admin
    admin.autodiscover()
    admin.site.login = secure_admin_login(admin.site.login)  # type: ignore[method-assign]


class FarmerProfileInline(admin.StackedInline):
    model = FarmerProfile
    can_delete = False
    extra = 0
    verbose_name_plural = _("Farmer Profile")


@admin.register(User)
class UserAdmin(auth_admin.UserAdmin):
    form = UserAdminChangeForm
    add_form = UserAdminCreationForm
    fieldsets = (
        (None, {"fields": ("username", "password")}),
        (_("Personal info"), {"fields": ("name", "email", "role")}),
        (
            _("Permissions"),
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                ),
            },
        ),
        (_("Important dates"), {"fields": ("last_login", "date_joined")}),
    )
    list_display = ["username", "name", "role", "is_superuser"]
    list_filter = ["role", "is_staff", "is_superuser", "is_active"]
    search_fields = ["username", "name", "email"]

    def get_inlines(
        self,
        request: HttpRequest,
        obj: User | None,
    ) -> list[type[InlineModelAdmin[Any, Any]]]:
        if obj is not None:
            return [FarmerProfileInline]
        return []


@admin.register(FarmerProfile)
class FarmerProfileAdmin(admin.ModelAdmin):
    list_display = [
        "user",
        "district",
        "soil_type",
        "land_area_acres",
        "primary_crop",
        "updated_at",
    ]
    list_filter = ["district", "soil_type"]
    search_fields = ["user__username", "user__name", "phone", "primary_crop"]
    readonly_fields = ["updated_at"]

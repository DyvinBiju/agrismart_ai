import contextlib

from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class UsersConfig(AppConfig):
    name = "agrismart_ai.users"
    verbose_name = _("Users")

    def ready(self) -> None:
        """Register signal handlers when the users app is ready."""
        with contextlib.suppress(ImportError):
            import agrismart_ai.users.signals  # noqa: F401, PLC0415

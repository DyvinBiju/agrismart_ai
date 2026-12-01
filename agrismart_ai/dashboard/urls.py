from django.urls import path

from .views import activity_create_view
from .views import activity_delete_view
from .views import activity_update_view
from .views import dashboard_index_view

app_name = "dashboard"
urlpatterns = [
    path("", view=dashboard_index_view, name="index"),
    path("activities/add/", view=activity_create_view, name="activity-create"),
    path(
        "activities/<int:pk>/edit/",
        view=activity_update_view,
        name="activity-update",
    ),
    path(
        "activities/<int:pk>/delete/",
        view=activity_delete_view,
        name="activity-delete",
    ),
]

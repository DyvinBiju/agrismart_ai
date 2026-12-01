from django.urls import path

from .views import disease_detection_index_view

app_name = "disease_detection"
urlpatterns = [
    path("", view=disease_detection_index_view, name="index"),
]

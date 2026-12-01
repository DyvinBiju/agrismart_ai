from django.urls import path

from .views import yield_prediction_index_view

app_name = "yield_prediction"
urlpatterns = [
    path("", view=yield_prediction_index_view, name="index"),
]

from django.urls import path

from .views import crop_recommendation_index_view

app_name = "crop_recommendation"
urlpatterns = [
    path("", view=crop_recommendation_index_view, name="index"),
]

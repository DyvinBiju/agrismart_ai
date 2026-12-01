from django.urls import path

from .views import fertilizer_index_view

app_name = "fertilizer"
urlpatterns = [
    path("", view=fertilizer_index_view, name="index"),
]

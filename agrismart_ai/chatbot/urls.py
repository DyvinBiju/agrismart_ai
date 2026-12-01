from django.urls import path

from .views import chatbot_index_view

app_name = "chatbot"
urlpatterns = [
    path("", view=chatbot_index_view, name="index"),
]

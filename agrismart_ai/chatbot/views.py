from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView


class ChatbotIndexView(LoginRequiredMixin, TemplateView):
    """Landing view for the bilingual English & Malayalam RAG agri-assistant."""

    template_name = "chatbot/index.html"


chatbot_index_view = ChatbotIndexView.as_view()

from django.urls import path
from .consumers import LawyerConsumer

websocket_urlpatterns = [
    path('ws/lawyerapp/', LawyerConsumer.as_asgi()),
]

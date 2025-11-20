from django.urls import path
from . import consumers

websocket_urlpatterns=[
    path('ws/AC/', consumers.Counts.as_asgi()),
    
]
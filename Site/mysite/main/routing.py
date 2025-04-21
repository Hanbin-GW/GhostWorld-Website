from django.urls import path,re_path
from . import consumers

websocket_urlpatterns = [
    # path('ws/ticket/<int:ticket_id>/', consumers.TicketConsumer.as_asgi()),
    re_path(r'^ws/ticket/(?P<ticket_id>\d+)/$', consumers.ChatConsumer.as_asgi()),
]

from django.urls import re_path
from . import consumers



websocket_urlspattern = [
    re_path(r'ws/chat/room/(?P<course_id>\d+)/$',consumers.Chatconsumer.as_asgi()),
]
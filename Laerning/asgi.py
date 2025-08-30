"""
ASGI config for Laerning project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.1/howto/deployment/asgi/
"""

import os
from channels.auth import AuthMiddlewareStack
from channels.routing import get_default_application
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter,URLRouter
from chat.routing import websocket_urlspattern


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Laerning.settings')
django_asgi_app = get_asgi_application()

application = ProtocolTypeRouter(
    {
        'http':django_asgi_app,
        'websocket':AuthMiddlewareStack(
            URLRouter(websocket_urlspattern)
        )
    }
)
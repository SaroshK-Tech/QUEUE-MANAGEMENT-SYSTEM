import os

from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
import EQMS_APP.routing

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'EQMS_PROJECT.settings')

#application = get_asgi_application()
application = ProtocolTypeRouter({
    'http':get_asgi_application(),
    'websocket':URLRouter(
        EQMS_APP.routing.websocket_urlpatterns
    )
})

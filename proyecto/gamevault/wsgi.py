import os
from django.core.wsgi import get_wsgi_application

# Configura el módulo de settings del proyecto
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gamevault.settings')

# Crea la aplicación WSGI
application = get_wsgi_application()

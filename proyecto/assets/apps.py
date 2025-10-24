from django.apps import AppConfig
from django.db.utils import OperationalError, ProgrammingError


class AssetsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'assets'

    def ready(self):
       
        try:
            from .models import Category 

            default_categories = [
                "Juego",
                "Mod",
                "Mapa",
                "Review",
                "Herramienta",
                "Otro"
            ]

            for cat in default_categories:
                Category.objects.get_or_create(name=cat)

        except (OperationalError, ProgrammingError):
            pass
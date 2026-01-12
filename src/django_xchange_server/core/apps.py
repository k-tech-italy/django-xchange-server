from django.apps import AppConfig


class CoreConfig(AppConfig):
    name = "django_xchange_server.core"
    default_auto_field = "django.db.models.AutoField"

    def ready(self):
        from django_xchange_server.core import admin  # noqa: F401

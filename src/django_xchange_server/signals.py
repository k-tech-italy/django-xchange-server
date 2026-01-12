from django.dispatch import Signal

django_xchange_server_version_upgraded = Signal(providing_args=['version'])
cli_django_xchange_server_upgrade_templates = Signal(providing_args=['verbosity', 'context'])
cli_django_xchange_server_execute_command = Signal(providing_args=['context' ])

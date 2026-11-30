from django.apps import AppConfig


class EventsConfig(AppConfig):
    name = 'events'

    def ready(self):
        import events.signals  # Import the signals module to register the signal handlers
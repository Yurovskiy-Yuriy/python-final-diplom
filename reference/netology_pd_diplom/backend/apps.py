from django.apps import AppConfig


class BackendConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "backend"

    def ready(self):
        """
        Для корректной работы email-уведомлений импортируем
        сигналы, чтобы они зарегистрировались при запуске приложения.
        """
        import backend.signals  # подключаем все декораторы @receiver
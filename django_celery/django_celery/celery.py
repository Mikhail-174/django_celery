import os
from celery import Celery
from celery.schedules import crontab


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_celery.settings')
# Устанавливает переменную окружения DJANGO_SETTINGS_MODULE
# Эта переменная указывает Django, какой файл настроек использовать
# Значение 'django_celery.settings' означает:
# модуль django_celery (папка/пакет)
# файл settings.py внутри него

app = Celery('publish', broker_connection_retry=False, broker_connection_retry_on_startup=True,)
# Создание экземпляра Celery:
# 'publish' - имя приложения (может быть любым, обычно соответствует проекту)
# Создает основной объект для работы с Celery
# Параметры подключения:
# broker_connection_retry=False - не повторять попытки подключения к брокеру при ошибке
# broker_connection_retry_on_startup=True - повторять попытки подключения при запуске worker'а

app.config_from_object('django.conf:settings')
# Берет все настройки из Django (settings.py)
# Использует их для конфигурации Celery
# Например: BROKER_URL, CELERY_RESULT_BACKEND, таймауты и т.д.

app.autodiscover_tasks()
# Автоматически ищет и регистрирует задачи (tasks) во всех установленных Django-приложениях
# Ищет файлы tasks.py в каждом приложении
# Регистрирует все функции, decorated с @shared_task

app.conf.beat_schedule = {
    "send-report-every-single-minute": {
        'task': 'publish.tasks.send_view_count_report',
        'schedule': crontab(),
    },
}
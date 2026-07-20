"""
Celery 应用配置
"""
import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nl2sql.settings')

app = Celery('nl2sql')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

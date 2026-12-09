from celery import Celery
from .config import settings
celery_app=Celery("web_prog",broker=settings.redis_url,backend=settings.redis_url)
@celery_app.task
def send_welcome_email(email:str): return {"email":email,"status":"queued"}
@celery_app.task
def rebuild_cache(): return {"status":"cache_rebuild_requested"}

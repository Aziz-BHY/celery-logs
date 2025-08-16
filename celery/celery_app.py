from celery import Celery
import time
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("/home/azizb/celery-logs/logs/worker.log"),
        logging.StreamHandler()
    ]
)

app = Celery("celery_app", broker="redis://localhost:6379/0")

app.conf.update(
    task_routes={"tasks.*": "default"},
    task_default_queue="default",
    result_backend="redis://localhost:6379/0",  # To store task results
    include=['tasks'],  # This ensures tasks are registered
    worker_log_format='%(asctime)s - %(task_name)s - %(task_id)s - %(levelname)s - %(message)s',
    worker_hijack_root_logger=False,  # Don't let Celery override root logger
)
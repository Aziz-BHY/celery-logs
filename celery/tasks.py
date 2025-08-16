from celery_app import app
import logging
from celery import current_task

# Create a custom logger for tasks
task_logger = logging.getLogger('tasks')

def get_task_logger():
    """Get a logger with task context information"""
    if current_task and current_task.request.id:
        task_id = current_task.request.id
        task_name = current_task.name
        # Create a logger name that includes the task ID
        logger_name = f"{task_name}[{task_id}]"
        return logging.getLogger(logger_name)
    else:
        return task_logger

@app.task
def add(x, y):
    logger = get_task_logger()
    logger.info(f"Adding {x} + {y}")
    return x + y

@app.task
def multiply(x, y):
    logger = get_task_logger()
    logger.info(f"Multiplying {x} * {y}")  # Fixed the bug: was + instead of *
    return x * y  # Fixed the bug: was + instead of *
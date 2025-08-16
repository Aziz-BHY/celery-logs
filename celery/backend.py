# backend.py - Flask backend to launch Celery tasks
from flask import Flask, request, jsonify
from celery import Celery
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    handlers=[
        logging.FileHandler("/home/azizb/celery-logs/logs/backend.log"),
        logging.StreamHandler()
    ]
)

# Initialize Flask app
app = Flask(__name__)

# Initialize Celery client (same config as worker)
celery_app = Celery("celery_app", broker="redis://localhost:6379/0")
celery_app.conf.update(
    task_routes={"tasks.*": "default"},
    task_default_queue="default",
)


@app.route('/task/add', methods=['POST'])
def launch_add_task():
    """Launch the add task"""
    try:
        data = request.get_json()
        
        # Extract parameters (adjust based on your task signature)
        x = data.get('x', 0)
        y = data.get('y', 0)
        
        # Launch the task asynchronously
        result = celery_app.send_task('tasks.add', args=[x, y])
        
        logging.info(f"Task launched with ID: {result.id}")
        
        return jsonify({
            "status": "success",
            "task_id": result.id,
            "message": f"Task launched with args: x={x}, y={y}"
        }), 202
        
    except Exception as e:
        logging.error(f"Error launching task: {str(e)}")
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500
    
@app.route('/task/multiply', methods=['POST'])
def launch_mult_task():
    """Launch the multiply task"""
    try:
        data = request.get_json()
        
        # Extract parameters (adjust based on your task signature)
        x = data.get('x', 0)
        y = data.get('y', 0)
        
        # Launch the task asynchronously
        result = celery_app.send_task('tasks.multiply', args=[x, y])
        
        logging.info(f"Task launched with ID: {result.id}")
        
        return jsonify({
            "status": "success",
            "task_id": result.id,
            "message": f"Task launched with args: x={x}, y={y}"
        }), 202
        
    except Exception as e:
        logging.error(f"Error launching task: {str(e)}")
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

if __name__ == '__main__':
    print("Starting Celery Task Backend...")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
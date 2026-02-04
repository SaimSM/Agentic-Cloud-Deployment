from dapr.clients import DaprClient
from typing import Dict, Any
import json
from datetime import datetime

# Assuming these are available from models
# from ..models.task import Task

PUBSUB_NAME = "pubsub-kafka" # Name of the Dapr pubsub component

async def publish_task_event(event_type: str, task_data: Dict[str, Any]):
    """
    Publishes a task-related event using Dapr Pub/Sub.
    """
    if not event_type.startswith("task."):
        raise ValueError("Event type must start with 'task.'")
    
    # Add common event metadata
    event_payload = {
        "event_id": f"{event_type}-{task_data.get('id')}-{datetime.utcnow().isoformat()}",
        "event_type": event_type,
        "spec_version": "1.0", # CloudEvents spec version
        "source": "backend-task-service",
        "timestamp": datetime.utcnow().isoformat(),
        "data": task_data
    }
    
    # Determine topic name based on event_type and versioning research
    # For now, using a simple convention as per T051 conceptual configuration
    topic_name = f"todo.{event_type.replace('.', '-')}.v1" 

    with DaprClient() as client:
        await client.publish_event(
            pubsub_name=PUBSUB_NAME,
            topic_name=topic_name,
            data=json.dumps(event_payload),
            data_content_type='application/json'
        )
    print(f"Published event '{event_type}' to topic '{topic_name}' with Dapr.")

# Example usage (would be called from repository/service layer)
# async def example_usage_create(task: Task):
#     task_dict = {
#         "id": task.id,
#         "user_id": task.user_id,
#         "title": task.title,
#         "description": task.description,
#         "completed": task.completed,
#         "created_at": task.created_at.isoformat()
#     }
#     await publish_task_event("task.created", task_dict)

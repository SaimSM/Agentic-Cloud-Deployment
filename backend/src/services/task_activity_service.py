from dapr.clients.grpc import DaprClient
from fastapi import FastAPI, APIRouter
import json
import logging
from typing import Dict, Any

from ..events.task_publisher import PUBSUB_NAME

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# This service would typically be a separate FastAPI application in a microservices architecture.
# For simplicity and to avoid circular imports, it's placed here for now.
# In a real scenario, this would have its own main.py and be a distinct Dapr-enabled service.

router = APIRouter()

# Dapr subscription endpoint
@router.get("/dapr/subscribe")
async def subscribe():
    """
    Dapr subscription endpoint.
    This endpoint is called by the Dapr sidecar to retrieve the list of topics
    the application wants to subscribe to.
    """
    logger.info("Dapr subscribe request received.")
    subscriptions = [
        {
            "pubsubname": PUBSUB_NAME,
            "topic": "todo.task-created.v1",
            "route": "/events/task-created"
        },
        {
            "pubsubname": PUBSUB_NAME,
            "topic": "todo.task-updated.v1",
            "route": "/events/task-updated"
        },
        {
            "pubsubname": PUBSUB_NAME,
            "topic": "todo.task-completed.v1",
            "route": "/events/task-completed"
        },
        {
            "pubsubname": PUBSUB_NAME,
            "topic": "todo.task-deleted.v1",
            "route": "/events/task-deleted"
        }
    ]
    logger.info(f"Dapr subscriptions: {json.dumps(subscriptions)}")
    return subscriptions

async def process_task_event(event_name: str, event_data: Dict[str, Any]):
    # Dapr wraps event data in a CloudEvents envelope.
    # We need to extract the actual event payload and its unique ID for idempotency.
    cloud_event_id = event_data.get('id', 'N/A')
    actual_data = event_data.get('data', {})
    
    logger.info(f"Processing {event_name} event with CloudEvent ID: {cloud_event_id}")
    logger.info(f"Actual event data: {actual_data}")
    # In a more robust system, 'cloud_event_id' would be stored to prevent reprocessing.
    # For this audit/logging service, logging it is sufficient for demonstrating awareness.

@router.post("/events/task-created")
async def task_created_event_handler(event_data: Dict[str, Any]):
    await process_task_event("TaskCreated", event_data)
    return {"status": "SUCCESS"}

@router.post("/events/task-updated")
async def task_updated_event_handler(event_data: Dict[str, Any]):
    await process_task_event("TaskUpdated", event_data)
    return {"status": "SUCCESS"}

@router.post("/events/task-completed")
async def task_completed_event_handler(event_data: Dict[str, Any]):
    await process_task_event("TaskCompleted", event_data)
    return {"status": "SUCCESS"}

@router.post("/events/task-deleted")
async def task_deleted_event_handler(event_data: Dict[str, Any]):
    await process_task_event("TaskDeleted", event_data)
    return {"status": "SUCCESS"}

# To run this "service" as a standalone FastAPI app (e.g., if extracted)
# if __name__ == "__main__":
#     import uvicorn
#     app = FastAPI()
#     app.include_router(router)
#     uvicorn.run(app, host="0.0.0.0", port=8002)
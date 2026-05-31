import uuid
from datetime import datetime, timedelta
from typing import Optional
from pydantic import BaseModel, Field

class EventMetadata(BaseModel):
    queue_depth: Optional[int] = None
    sku_zone: Optional[str] = None
    session_seq: int

class StoreEvent(BaseModel):
    event_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    store_id: str
    camera_id: str
    visitor_id: str
    event_type: str
    timestamp: str
    zone_id: Optional[str] = None
    dwell_ms: int
    is_staff: bool
    confidence: float
    metadata: EventMetadata

def generate_timestamp(frame_offset: int, fps: float = 15.0) -> str:
    base_time = datetime(2026, 3, 3, 14, 0, 0)
    seconds_passed = frame_offset / fps
    event_time = base_time + timedelta(seconds=seconds_passed)
    return event_time.strftime("%Y-%m-%dT%H:%M:%SZ")
import sqlite3
from pydantic import BaseModel, model_validator
from typing import Optional, Any, Dict

class TrackingEventBase(BaseModel):
    event_id: str
    store_id: str
    camera_id: str
    visitor_id: str
    event_type: str
    timestamp: str
    zone_id: str
    dwell_ms: int
    is_staff: int
    confidence: float
    session_seq: Optional[int] = None
    sku_zone: Optional[str] = None

    @model_validator(mode="before")
    @classmethod
    def extract_metadata_fields(cls, data: Any) -> Any:
        if isinstance(data, dict):
            metadata = data.get("metadata")
            if isinstance(metadata, dict):
                if "session_seq" in metadata and data.get("session_seq") is None:
                    data["session_seq"] = metadata["session_seq"]
                if "sku_zone" in metadata and data.get("sku_zone") is None:
                    data["sku_zone"] = metadata["sku_zone"]
            
            if isinstance(data.get("is_staff"), bool):
                data["is_staff"] = 1 if data["is_staff"] else 0
                
            if data.get("session_seq") is None:
                data["session_seq"] = 1
        return data

def init_db():
    conn = sqlite3.connect("store_intelligence.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            event_id TEXT PRIMARY KEY,
            store_id TEXT,
            camera_id TEXT,
            visitor_id TEXT,
            event_type TEXT,
            timestamp TEXT,
            zone_id TEXT,
            dwell_ms INTEGER,
            is_staff INTEGER,
            confidence REAL,
            session_seq INTEGER,
            sku_zone TEXT
        )
    """)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
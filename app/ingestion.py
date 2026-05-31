from fastapi import APIRouter, HTTPException
from typing import List
from app.models import TrackingEventBase
import sqlite3

router = APIRouter()

@router.post("/events/ingest")
def ingest_tracking_events(events: List[TrackingEventBase]):
    conn = sqlite3.connect("store_intelligence.db")
    cursor = conn.cursor()
    try:
        for event in events:
            cursor.execute("""
                INSERT INTO events (
                    event_id, store_id, camera_id, visitor_id, event_type, 
                    timestamp, zone_id, dwell_ms, is_staff, confidence, 
                    session_seq, sku_zone
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                event.event_id, event.store_id, event.camera_id, event.visitor_id, 
                event.event_type, event.timestamp, event.zone_id, event.dwell_ms, 
                event.is_staff, event.confidence, event.session_seq, event.sku_zone
            ))
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()
    return {"status": "success", "records_ingested": len(events)}
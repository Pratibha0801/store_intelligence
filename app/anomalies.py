from fastapi import APIRouter
import sqlite3

router = APIRouter()
from fastapi import APIRouter
import sqlite3

router = APIRouter()

@router.get("/stores/{store_id}/anomalies")
def detect_store_anomalies(store_id: str):
    conn = sqlite3.connect("store_intelligence.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT visitor_id, COUNT(*) as frame_count 
        FROM events 
        WHERE store_id = ? 
        GROUP BY visitor_id
    """, (store_id,))
    rows = cursor.fetchall()
    conn.close()
    anomalies = []
    for row in rows:
        if row[1] > 5000:
            anomalies.append({
                "visitor_id": row[0],
                "issue": "Loitering or tracking loop anomaly",
                "frame_count": row[1]
            })
    return {"store_id": store_id, "anomalies": anomalies}
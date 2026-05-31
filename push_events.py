import json
import os
import requests

def push_stored_events(file_path: str, target_url: str):
    if not os.path.exists(file_path):
        return
        
    events_batch = []
    
    with open(file_path, "r") as f:
        for line in f:
            if not line.strip():
                continue
            events_batch.append(json.loads(line.strip()))
            
            if len(events_batch) == 500:
                try:
                    response = requests.post(target_url, json=events_batch)
                    print(response.json())
                except Exception as e:
                    print(f"Transmission failed: {e}")
                events_batch = []
                
    if events_batch:
        try:
            response = requests.post(target_url, json=events_batch)
            print(response.json())
        except Exception as e:
            print(f"Transmission failed: {e}")

if __name__ == "__main__":
    push_stored_events(
        file_path="events/detected_events.jsonl",
        target_url="http://127.0.0.1:8000/events/ingest"
    )
    
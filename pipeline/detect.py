import torch
import functools

original_load = torch.load
def customized_load(*args, **kwargs):
    if 'weights_only' in kwargs:
        kwargs['weights_only'] = False
    else:
        args = list(args)
        if len(args) >= 3:
            args[2] = False 
        else:
            kwargs['weights_only'] = False
    return original_load(*args, **kwargs)

torch.load = customized_load

import json
import cv2
from ultralytics import YOLO
from emit import StoreEvent, EventMetadata, generate_timestamp

def process_video(video_path: str, store_id: str, camera_id: str, output_jsonl_path: str):
    model = YOLO("yolov8n.pt")
    
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Error: Could not open video file {video_path}")
        return

    fps = cap.get(cv2.CAP_PROP_FPS) or 15.0
    frame_count = 0
    
    active_sessions = {}

    with open(output_jsonl_path, "w") as out_file:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break 

            frame_count += 1

            results = model.track(source=frame, persist=True, tracker="bytetrack.yaml", classes=[0], verbose=False)
            
            if results[0].boxes is None or results[0].boxes.id is None:
                continue

            boxes = results[0].boxes.xyxy.cpu().numpy()
            track_ids = results[0].boxes.id.cpu().numpy().astype(int)
            confidences = results[0].boxes.conf.cpu().numpy()

            for box, track_id, conf in zip(boxes, track_ids, confidences):
                visitor_token = f"VIS_{track_id}"
                timestamp_str = generate_timestamp(frame_count, fps)
                
                if visitor_token not in active_sessions:
                    active_sessions[visitor_token] = 1
                    event_type = "ENTRY"
                else:
                    active_sessions[visitor_token] += 1
                    event_type = "ZONE_ENTER"

                event = StoreEvent(
                    store_id=store_id,
                    camera_id=camera_id,
                    visitor_id=visitor_token,
                    event_type=event_type,
                    timestamp=timestamp_str,
                    zone_id="MAIN_FLOOR",
                    dwell_ms=0,
                    is_staff=False, 
                    confidence=float(conf),
                    metadata=EventMetadata(
                        session_seq=active_sessions[visitor_token],
                        sku_zone="GENERAL"
                    )
                )

                out_file.write(json.dumps(event.model_dump()) + "\n")

        cap.release()
        print(f"Finished processing! Events saved to {output_jsonl_path}")

if __name__ == "__main__":
    process_video(
        video_path="CCTV Footage/CAM 2.mp4", 
        store_id="STORE_BLR_002",
        camera_id="CAM_ENTRY_01",
        output_jsonl_path="events/detected_events.jsonl"
    )
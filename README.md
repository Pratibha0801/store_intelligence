### 1. Edge-Inference Machine Vision Pipeline (`pipeline/`)
* **Object Detection Subsystem**: Utilizes `yolov8n.pt` (YOLOv8-Nano) pre-trained on the COCO dataset to locate human targets across varying focal lengths and perspective distortions without training overhead.
* **Spatial Tracking Subsystem**: Feeds bounding box tracking arrays into a Kalman Filter-driven ByteTrack algorithm to assign unique persistence IDs (`visitor_id`) frame-over-frame.
* **Temporal Syncing Engine**: Emits trajectory updates containing calculated coordinates, structural camera labels, and synchronized spatial timestamps mapped to a localized storage stream (`events/detected_events.jsonl`).

### 2. High-Throughput Analytics Serving Core (`app/`)
* **FastAPI Request Matrix**: Serves multi-layered asynchronous execution routers to handle concurrent data push payloads cleanly.
* **Pydantic Validation Framework**: Implements deep context model validators to process raw input objects. It structurally unpacks nested `metadata` payloads (e.g., pulling tracking constants like `session_seq` up to the root level) and sanitizes native python object types into database-compatible layouts on the fly.
* **Relational Storage Matrix**: Runs an internal SQLite database layer storing the data payload logs.
* **Data Core Aggregation Blending**: Joins unique spatial footprints out of the SQL layer with invoice lister details handled via Pandas from local Point of Sale data pools (`Brigade_Bangalore_10_April_26 (1)bc6219c.csv`), computing conversion metrics automatically.

---

## Complete Feature Set

* **Cross-Camera Visitor Deduplication**: Tracks individual customers cleanly across separate camera setups (`CAM_1` through `CAM_5`), applying strict SQL `DISTINCT` aggregations to protect traffic metrics from inflating when individuals drift between visual areas.
* **Metadata Normalization Gateways**: Features pre-validators that resolve type errors and structural nesting mismatches automatically, eliminating schema boundary rejections.
* **Production-Aware Structural Routing**: Implements data matching fallback layers. If a synthetic camera label (e.g., `"STORE_BLR_002"`) lacks direct alignment in the POS spreadsheet, the engine searches for structural substring tags (e.g., matching `"002"` or `"1008"`) or pulls from local index constants to secure non-zero calculations.
* **Sub-Second Storage Profiling**: Utilizes aggressive `.gitignore` and `.dockerignore` filters to block heavy system files, training logs, and media caches from blooming remote repositories or container contextual limits.

---

## Repository File Tree

```text
├── CCTV Footage/             # Input repository for raw mp4 multi-camera streams
│   ├── CAM 1.mp4
│   └── ...
├── app/                      # Microservice analytics API wrapper core
│   ├── anomalies.py          # Monitors loop behaviors and visitor loitering patterns
│   ├── funnel.py             # Computes step drop-off ratios down the purchase funnel
│   ├── health.py             # Validates foundational container routing states
│   ├── ingestion.py          # Executes bulk insertion routines into local SQL storage
│   ├── main.py               # Instantiates FastAPI application and hooks routers
│   ├── metrics.py            # Computes floating-point conversion metrics
│   └── models.py             # Houses Pydantic pre-validators and handles SQL layout setup
├── docs/                     # Engineering design choices and architectural records
│   ├── CHOICES.md
│   └── DESIGN.md
├── pipeline/                 # Computer vision tracking submodules
│   ├── detect.py             # Drives frame-by-frame YOLOv8/ByteTrack tracking cycles
│   └── emit.py               # Provides timestamp calculations for matching operations
├── .dockerignore             # Safeguards container contextual directories
├── .gitignore                # Drops binary models, storage engines, and footage arrays
├── Dockerfile                # Builds local application stack containers
├── docker-compose.yml        # Orchestrates operational application microservices
├── push_events.py            # Mass transfers local jsonl tracking logs into endpoints
├── requirements.txt          # Explicitly indexes exact Python microservice packages
└── store_intelligence.db     # Local operational SQLite relational schema database

# Terminal 1: Setup and start the server
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000

# Terminal 2: Run video inference and ingest data
source .venv/bin/activate
python pipeline/detect.py
python push_events.py

# Terminal 2: Verify active metrics endpoints
curl -X GET http://127.0.0.1:8000/health
curl -X GET "http://127.0.0.1:8000/stores/STORE_BLR_002/metrics?camera_id=CAM_ENTRY_01"
curl -X GET "http://127.0.0.1:8000/stores/STORE_BLR_002/funnel?camera_id=CAM_ENTRY_01"

# System Architecture Design Overview

### Architecture Workflow Topology
The application is structured around a decoupled data-collection and processing architecture:

1. **Sensing Layer (Pipeline):** Decodes raw video streams via OpenCV, flags human classes using YOLOv8, tracks trajectories using ByteTrack, and stream-serializes spatial positions into JSON lines.
2. **Transport Layer (Ingest API):** A FastAPI gateway validating batched JSON frames and streaming bulk updates directly to the database layer.
3. **Storage & Analytics Layer (SQLite/Engine):** Performs windowed look-back joins across timestamp ranges to marry transaction logs to unique customer tracks.

### AI-Assisted Decisions & Critique
During the architectural phase, I prompted an LLM to design an end-to-end event mapping workflow. The AI suggested setting up an asynchronous broker (like Redis or Kafka) between the video ingestion pipeline and the database engine to handle event routing. 

I manually overrode this recommendation and opted for a direct batch-POST HTTP strategy. Adding an asynchronous message broker would introduce unnecessary architectural complexity for an individual retail store deployment. Instead, grouping tracking logs into batches of up to 500 items directly over a REST interface satisfies our constraints, minimizes memory footprints, and ensures the system remains portable and maintainable.
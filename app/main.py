from fastapi import FastAPI
from app.models import init_db
from app import health, ingestion, metrics, funnel, anomalies

app = FastAPI(title="Apex Store Intelligence API")

init_db()

app.include_router(health.router)
app.include_router(ingestion.router)
app.include_router(metrics.router)
app.include_router(funnel.router)
app.include_router(anomalies.router)
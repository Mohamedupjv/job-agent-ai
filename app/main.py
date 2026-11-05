from datetime import datetime, timezone
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Job Agent IA", version="0.1.0", description="API de base pour l'agent de candidature")

class HealthResponse(BaseModel):
    status: str
    service: str
    timestamp: str

@app.get("/", tags=["System"])
def root():
    return {"message": "Job Agent IA est en ligne", "version": "0.1.0", "docs": "/docs"}

@app.get("/health", response_model=HealthResponse, tags=["System"])
def health():
    return HealthResponse(status="ok", service="job-agent-ai", timestamp=datetime.now(timezone.utc).isoformat())

@app.get("/preferences", tags=["Configuration"])
def preferences():
    return {"contracts": ["CDI", "CDD"], "primary_locations": ["Île-de-France", "Oise", "Télétravail"], "secondary_countries": ["Suisse", "Luxembourg", "Royaume-Uni"], "international_minimum_match": 90, "roles": ["Data Engineer", "Data Analyst", "Développeur", "Consultant informatique", "Gestion de projet", "Amélioration continue"], "search_interval_hours": 4, "application_mode": "dry_run", "auto_submit_requested": True}

from app.profile_loader import load_candidate_profile


@app.get("/profile/status", tags=["Profil candidat"])
def profile_status():
    try:
        profile = load_candidate_profile()

        return {
            "status": "ok",
            "profile_loaded": True,
            "profile_valid": isinstance(profile, dict)
        }

    except Exception:
        return {
            "status": "error",
            "profile_loaded": False,
            "profile_valid": False
        }

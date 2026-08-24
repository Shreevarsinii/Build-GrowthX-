import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse

from app.config import settings
from app.database import init_db, SessionLocal
from app.seed_data import seed_database
from app.routers import shopping, merchant, agents, demo

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="GrowthX — AI Agentic Commerce & Revenue Optimization Platform"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Database & Seed
@app.on_event("startup")
def startup_db():
    init_db()
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()

# Include API Routers
app.include_router(shopping.router, prefix=settings.API_PREFIX)
app.include_router(merchant.router, prefix=settings.API_PREFIX)
app.include_router(agents.router, prefix=settings.API_PREFIX)
app.include_router(demo.router, prefix=settings.API_PREFIX)

@app.get("/api/health")
def health_check():
    return {
        "status": "online",
        "app": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "mode": "LIVE AI MODE" if settings.is_live_ai_mode else "DEMO AI MODE"
    }

# Serve Frontend static files if frontend build directory exists
frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "frontend"))
if os.path.exists(frontend_dir):
    @app.get("/")
    def serve_index():
        return FileResponse(os.path.join(frontend_dir, "index.html"))
        
    app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

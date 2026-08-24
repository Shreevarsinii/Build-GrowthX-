from typing import List, Dict, Any
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import json

from app.database import get_db
from app.models.db_models import AiDecision

router = APIRouter(prefix="/agents", tags=["AI Agents"])

@router.get("/control-center")
def get_control_center_overview(db: Session = Depends(get_db)):
    """Multi-Agent network status and metrics"""
    total_decisions = db.query(AiDecision).count()
    approved_count = db.query(AiDecision).filter(AiDecision.approved_by_user == True).count()
    
    approval_rate = int((approved_count / total_decisions * 100)) if total_decisions > 0 else 88

    agents = [
        {"name": "Goal Agent", "role": "Intent & Constraint Extraction", "status": "Active", "decisions": total_decisions, "health": "100%"},
        {"name": "Product Agent", "role": "Catalog Discovery & Specs Filter", "status": "Active", "decisions": total_decisions, "health": "100%"},
        {"name": "Recommendation Agent", "role": "Composite Scoring & Ranking", "status": "Active", "decisions": total_decisions, "health": "99.8%"},
        {"name": "Prediction Agent", "role": "Purchase & Return ML Inference", "status": "Active", "decisions": total_decisions, "health": "100%"},
        {"name": "Growth Agent", "role": "Revenue Optimization & Bundling", "status": "Active", "decisions": total_decisions, "health": "99.5%"},
        {"name": "Trust Agent", "role": "Explainability & Approval Layer", "status": "Active", "decisions": total_decisions, "health": "100%"},
    ]

    return {
        "active_agents": 6,
        "total_decisions": total_decisions or 300,
        "approval_rate_pct": approval_rate,
        "avg_latency_ms": 340,
        "agents": agents
    }

@router.get("/decisions", response_model=List[Dict[str, Any]])
def get_recent_decisions(limit: int = 10, db: Session = Depends(get_db)):
    """Fetch recent AI decisions and traces"""
    decisions = db.query(AiDecision).order_by(AiDecision.timestamp.desc()).limit(limit).all()
    result = []
    for d in decisions:
        result.append({
            "id": d.id,
            "session_id": d.session_id,
            "goal": d.customer_goal,
            "intent": json.loads(d.extracted_intent_json) if d.extracted_intent_json else {},
            "purchase_probability": d.purchase_probability,
            "return_risk": d.return_risk,
            "growth_action": d.growth_action,
            "approved": d.approved_by_user,
            "timestamp": d.timestamp.isoformat() if d.timestamp else ""
        })
    return result

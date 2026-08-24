from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from growthx_app.database import get_db
from growthx_app.models.schemas import CustomerGoalRequest, FullDecisionTraceResponse
from growthx_app.services.agent_service import agent_orchestrator

router = APIRouter(prefix="/demo", tags=["Demo Runner"])

@router.post("/run", response_model=FullDecisionTraceResponse)
def run_end_to_end_demo(db: Session = Depends(get_db)):
    req = CustomerGoalRequest(
        goal_text="I am a student and want to build a basic AI/ML workstation under ₹80,000.",
        customer_id="cust-demo-101",
        session_id="sess-judge-demo"
    )
    return agent_orchestrator.process_customer_goal(req, db)

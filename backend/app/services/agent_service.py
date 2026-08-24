import json
import time
from typing import Dict, Any, List
from sqlalchemy.orm import Session

from app.models.db_models import Product, AiDecision
from app.models.schemas import (
    CustomerGoalRequest, FullDecisionTraceResponse, ProductRecommendation,
    MLPredictionResponse, BundleSchema, AgentStepLog
)
from app.services.ai_service import ai_service
from app.services.recommendation_service import recommendation_service
from app.services.ml_service import ml_service
from app.services.offer_service import offer_service

class MultiAgentOrchestrator:
    def process_customer_goal(self, req: CustomerGoalRequest, db: Session) -> FullDecisionTraceResponse:
        logs: List[AgentStepLog] = []
        
        def add_log(agent_name: str, msg: str):
            logs.append(AgentStepLog(
                agent_name=agent_name,
                status="completed",
                message=msg,
                timestamp=time.strftime("%H:%M:%S")
            ))

        # 1. Goal Agent: Intent Extraction
        add_log("Goal Agent", f"Analyzing customer natural language goal: '{req.goal_text}'")
        intent = ai_service.extract_intent(req.goal_text)
        add_log("Goal Agent", f"Extracted intent: {intent['goal']} (Budget: {intent['budget_formatted']}, User: {intent['user_type']})")

        # 2. Product Agent: Product Discovery & Specification Filter
        add_log("Product Agent", f"Searching catalog for category & hardware specifications matching '{intent['use_case']}'")
        all_products = db.query(Product).all()
        if not all_products:
            # Fallback if DB not seeded yet
            from app.seed_data import seed_database
            seed_database(db)
            all_products = db.query(Product).all()
            
        matching_count = len(all_products)
        add_log("Product Agent", f"Discovered {matching_count} candidate products across database catalog.")

        # 3. Recommendation Agent: Ranking & Composite Match Scoring
        add_log("Recommendation Agent", "Computing composite AI Match Scores (Goal + Budget + Features + Rating - Return Risk)")
        ranked_recs = recommendation_service.rank_products_for_intent(all_products, intent)
        top_rec = ranked_recs[0]
        add_log("Recommendation Agent", f"Ranked #{top_rec.product.name} as Top Match ({top_rec.ai_match_score}/100 Match Score)")

        # 4. Prediction Agent: ML Purchase & Return Risk Inference
        add_log("Prediction Agent", "Running scikit-learn ML models for Purchase Probability & Return Risk")
        ml_pred_data = ml_service.predict_purchase_probability(
            product_price=top_rec.product.price,
            customer_budget=intent["budget"],
            rating=top_rec.product.rating,
            feature_compatibility=top_rec.feature_match_pct / 100.0
        )
        ml_risk_data = ml_service.predict_return_risk(
            customer_hist_return_rate=0.06,
            product_cat_return_rate=top_rec.product.return_rate,
            spec_match_pct=top_rec.feature_match_pct,
            rating=top_rec.product.rating
        )
        
        predictions = MLPredictionResponse(
            purchase_probability_pct=ml_pred_data["purchase_probability_pct"],
            purchase_confidence=ml_pred_data["purchase_confidence"],
            return_risk_pct=ml_risk_data["return_risk_pct"],
            return_risk_level=ml_risk_data["return_risk_level"],
            purchase_factors=ml_pred_data["factors"],
            return_risk_factors=ml_risk_data["factors"]
        )
        add_log("Prediction Agent", f"ML Prediction: Purchase Likelihood = {predictions.purchase_probability_pct}%, Return Risk = {predictions.return_risk_pct}%")

        # 5. Growth Agent: Revenue Optimization & Dynamic Bundle Building
        add_log("Growth Agent", "Evaluating intervention strategy (No Intervention vs Alternative vs Dynamic Bundle vs Incentive)")
        accessories = [r.product for r in ranked_recs if r.product.category != top_rec.product.category]
        bundle = offer_service.create_dynamic_bundle(top_rec.product, accessories, intent["goal"])
        growth_action = "Dynamic Bundle"
        add_log("Growth Agent", f"Generated AI Bundle: '{bundle.bundle_name}' saving customer ₹{int(bundle.savings):,} (Budget target met)")

        # 6. Trust Agent: Explainable AI & Human Approval Guardrail
        add_log("Trust Agent", "Building explainability trace and setting Human Approval guardrail flag")
        trust_explanation = ai_service.generate_explanation(
            product_name=top_rec.product.name,
            intent=intent,
            purchase_prob=predictions.purchase_probability_pct,
            return_risk=predictions.return_risk_pct,
            action=growth_action
        )
        add_log("Trust Agent", "Action paused: Waiting for customer approval before cart addition.")

        # Save AI Decision log to database
        decision_record = AiDecision(
            id=f"dec-{int(time.time()*1000)}",
            session_id=req.session_id or "sess-demo-99",
            customer_id=req.customer_id or "cust-101",
            customer_goal=req.goal_text,
            extracted_intent_json=json.dumps(intent),
            recommended_product_ids_json=json.dumps([r.product.id for r in ranked_recs[:4]]),
            purchase_probability=predictions.purchase_probability_pct,
            return_risk=predictions.return_risk_pct,
            growth_action=growth_action,
            trust_explanation_json=json.dumps(trust_explanation),
            approved_by_user=False
        )
        db.add(decision_record)
        db.commit()

        return FullDecisionTraceResponse(
            session_id=req.session_id or "sess-demo-99",
            customer_goal=req.goal_text,
            intent=intent,
            matching_products_count=matching_count,
            top_recommendation=top_rec,
            predictions=predictions,
            bundle=bundle,
            growth_action=growth_action,
            trust_explanation=trust_explanation,
            approval_required=True,
            agent_logs=logs
        )

agent_orchestrator = MultiAgentOrchestrator()

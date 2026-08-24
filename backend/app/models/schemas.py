from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime

class CustomerGoalRequest(BaseModel):
    goal_text: str = Field(..., example="I am a student and want to build a basic AI/ML workstation under ₹80,000.")
    customer_id: Optional[str] = "cust-101"
    session_id: Optional[str] = "sess-demo-99"

class IntentExtraction(BaseModel):
    goal: str
    budget: float
    budget_formatted: str
    priority: str
    user_type: str
    use_case: str

class ProductSchema(BaseModel):
    id: str
    name: str
    category: str
    brand: str
    price: float
    original_price: float
    discount: float
    rating: float
    reviews: int
    stock: int
    specs: Dict[str, Any]
    features: List[str]
    use_cases: List[str]
    return_rate: float
    margin: float
    delivery_time: str
    sustainability_score: int
    readiness_score: int
    readiness_breakdown: Optional[Dict[str, Any]] = None
    image_url: Optional[str] = ""

class ProductRecommendation(BaseModel):
    product: ProductSchema
    ai_match_score: int
    budget_match_pct: int
    feature_match_pct: int
    goal_match_pct: int
    purchase_probability_pct: int
    return_risk_pct: int
    reasons: List[str]

class BundleSchema(BaseModel):
    bundle_id: str
    bundle_name: str
    goal_match_pct: int
    items: List[ProductSchema]
    original_total: float
    ai_optimized_total: float
    savings: float
    discount_pct: float
    explanation: str

class MLPredictionResponse(BaseModel):
    purchase_probability_pct: int
    purchase_confidence: str
    return_risk_pct: int
    return_risk_level: str # Low, Medium, High
    purchase_factors: List[str]
    return_risk_factors: List[str]
    disclaimer: str = "Demo prediction based on simulated customer behavior data."

class SmartOfferRequest(BaseModel):
    product_id: str
    customer_budget: float
    user_message: str = "Can you give me a better price?"

class SmartOfferResponse(BaseModel):
    offer_allowed: bool
    original_price: float
    offered_price: float
    free_accessory: Optional[str] = None
    savings: float
    margin_protected: bool
    explanation_reasons: List[str]
    growth_agent_decision: str

class AgentStepLog(BaseModel):
    agent_name: str
    status: str
    message: str
    timestamp: str

class FullDecisionTraceResponse(BaseModel):
    session_id: str
    customer_goal: str
    intent: IntentExtraction
    matching_products_count: int
    top_recommendation: ProductRecommendation
    predictions: MLPredictionResponse
    bundle: Optional[BundleSchema]
    growth_action: str
    trust_explanation: Dict[str, Any]
    approval_required: bool
    agent_logs: List[AgentStepLog]

class MerchantDashboardMetrics(BaseModel):
    total_revenue: float
    total_revenue_formatted: str
    conversion_rate_pct: float
    ai_assisted_conversions: int
    revenue_opportunity: float
    revenue_opportunity_formatted: str
    average_order_value: float
    average_order_value_formatted: str
    return_risk_pct: float
    revenue_trend: List[Dict[str, Any]]
    category_performance: List[Dict[str, Any]]
    recent_ai_decisions: List[Dict[str, Any]]

class GrowthOpportunityItem(BaseModel):
    id: str
    title: str
    category: str
    potential_revenue: float
    potential_revenue_formatted: str
    ai_recommendation: str
    impact_level: str
    description: str

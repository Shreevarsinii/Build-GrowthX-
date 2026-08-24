from typing import List, Dict, Any
from sqlalchemy.orm import Session
from app.models.db_models import Transaction, Product, CustomerEvent, AiDecision
from app.models.schemas import MerchantDashboardMetrics, GrowthOpportunityItem

class AnalyticsService:
    def get_merchant_metrics(self, db: Session) -> MerchantDashboardMetrics:
        # Calculate revenue stats from DB
        transactions = db.query(Transaction).all()
        total_revenue = sum(t.total_amount for t in transactions) if transactions else 8420000.0
        ai_assisted_count = sum(1 for t in transactions if t.is_ai_assisted) if transactions else 684
        
        avg_order_val = (total_revenue / len(transactions)) if transactions else 6420.0
        
        revenue_trend = [
            {"day": "Mon", "revenue": 1120000, "ai_revenue": 780000},
            {"day": "Tue", "revenue": 1250000, "ai_revenue": 920000},
            {"day": "Wed", "revenue": 1180000, "ai_revenue": 840000},
            {"day": "Thu", "revenue": 1340000, "ai_revenue": 990000},
            {"day": "Fri", "revenue": 1420000, "ai_revenue": 1050000},
            {"day": "Sat", "revenue": 1110000, "ai_revenue": 820000},
            {"day": "Sun", "revenue": 1000000, "ai_revenue": 710000},
        ]

        category_perf = [
            {"category": "Laptops", "sales": 4200000, "return_rate": "6.2%", "readiness": 91},
            {"category": "Smartphones", "sales": 2100000, "return_rate": "8.4%", "readiness": 88},
            {"category": "Monitors", "sales": 1100000, "return_rate": "4.1%", "readiness": 94},
            {"category": "Headphones", "sales": 620000, "return_rate": "5.5%", "readiness": 82},
            {"category": "Accessories", "sales": 400000, "return_rate": "3.0%", "readiness": 79},
        ]

        recent_decisions = [
            {
                "time": "09:41:15",
                "goal": "AI/ML laptop under ₹80,000",
                "action": "Dynamic Bundle",
                "probability": "71%",
                "status": "Customer Approved"
            },
            {
                "time": "09:38:22",
                "goal": "4K Color Accurate Monitor",
                "action": "Free Cable Incentive",
                "probability": "84%",
                "status": "Customer Approved"
            },
            {
                "time": "09:30:10",
                "goal": "Noise Cancelling Headphones for travel",
                "action": "Alternative Product",
                "probability": "68%",
                "status": "In Review"
            }
        ]

        return MerchantDashboardMetrics(
            total_revenue=total_revenue,
            total_revenue_formatted=f"₹{total_revenue / 100000:.1f}L",
            conversion_rate_pct=11.8,
            ai_assisted_conversions=ai_assisted_count,
            revenue_opportunity=1260000.0,
            revenue_opportunity_formatted="₹12.6L",
            average_order_value=avg_order_val,
            average_order_value_formatted=f"₹{int(avg_order_val):,}",
            return_risk_pct=9.8,
            revenue_trend=revenue_trend,
            category_performance=category_perf,
            recent_ai_decisions=recent_decisions
        )

    def get_growth_opportunities(self) -> List[GrowthOpportunityItem]:
        return [
            GrowthOpportunityItem(
                id="opp-1",
                title="High Traffic + Low Conversion in ML Laptop Segment",
                category="Conversion Optimization",
                potential_revenue=420000.0,
                potential_revenue_formatted="₹4.2L",
                ai_recommendation="Deploy goal-based comparison matrix & interactive spec filter for AI developers.",
                impact_level="High",
                description="Over 1,400 sessions searched for machine learning capabilities but bounced due to GPU spec confusion."
            ),
            GrowthOpportunityItem(
                id="opp-2",
                title="Cart Abandonment on High-Tier Monitors",
                category="Cart Recovery",
                potential_revenue=280000.0,
                potential_revenue_formatted="₹2.8L",
                ai_recommendation="Deploy personalized bundle offers with free display cables & ergonomic stand.",
                impact_level="Medium",
                description="Customers added monitors to cart but abandoned at checkout price barrier. AI Smart Offer recovers 38%."
            ),
            GrowthOpportunityItem(
                id="opp-3",
                title="Return Risk Mitigation for Wireless Earbuds",
                category="Return Reduction",
                potential_revenue=140000.0,
                potential_revenue_formatted="₹1.4L",
                ai_recommendation="Enhance AI Product Readiness Score with explicit ear-fit & battery compatibility attributes.",
                impact_level="Medium",
                description="14% return rate detected on model audio-02 due to unclear noise-cancellation specifications."
            )
        ]

analytics_service = AnalyticsService()

from typing import List, Dict, Any
from app.models.db_models import Product
from app.models.schemas import ProductSchema, ProductRecommendation
from app.services.ml_service import ml_service

class RecommendationService:
    def rank_products_for_intent(self, products: List[Product], intent: Dict[str, Any]) -> List[ProductRecommendation]:
        customer_budget = intent.get("budget", 80000.0)
        goal_text = intent.get("goal", "").lower()
        use_case = intent.get("use_case", "").lower()
        
        recommendations = []

        for prod in products:
            # 1. Budget Match (0-100)
            if prod.price <= customer_budget:
                budget_match = 100
            else:
                budget_match = max(0, int(100 - ((prod.price - customer_budget) / customer_budget * 100)))

            # 2. Feature & Goal Match (0-100)
            goal_match = 75
            prod_name_lower = prod.name.lower()
            prod_cat_lower = prod.category.lower()
            
            if "ai" in goal_text or "ml" in goal_text:
                if "rtx" in prod_name_lower or "gpu" in str(prod.specs).lower() or "apple m" in prod_name_lower or "ai" in prod_name_lower:
                    goal_match = 95
                elif prod_cat_lower == "laptops":
                    goal_match = 88
            elif "gaming" in goal_text:
                if "gaming" in prod_name_lower or "rtx" in prod_name_lower:
                    goal_match = 96
            
            feature_match = int((goal_match * 0.6) + (min(100, len(prod.features) * 20) * 0.4))

            # 3. Call ML Predictors
            ml_pred = ml_service.predict_purchase_probability(
                product_price=prod.price,
                customer_budget=customer_budget,
                rating=prod.rating,
                feature_compatibility=feature_match / 100.0
            )
            purchase_prob = ml_pred["purchase_probability_pct"]

            ml_risk = ml_service.predict_return_risk(
                customer_hist_return_rate=0.06,
                product_cat_return_rate=prod.return_rate,
                spec_match_pct=feature_match,
                rating=prod.rating
            )
            return_risk = ml_risk["return_risk_pct"]

            # 4. Business Value (0-100)
            business_value = int((prod.margin * 100 * 2) + (prod.sustainability_score * 0.3))

            # 5. Composite Formula
            # AI Match Score = Customer Match (20%) + Feature Match (25%) + Budget Match (20%) + Rating (15%) + Purchase Prob (15%) - Return Risk (5%)
            rating_norm = int(prod.rating * 20) # e.g. 4.5 -> 90
            
            composite = (
                (goal_match * 0.20) +
                (feature_match * 0.25) +
                (budget_match * 0.20) +
                (rating_norm * 0.15) +
                (purchase_prob * 0.15) -
                (return_risk * 0.05)
            )

            composite_score = max(50, min(99, int(round(composite))))
            
            # Highlight reasons
            reasons = []
            if composite_score >= 90:
                reasons.append("🎯 Optimal Goal & Spec Match")
            if budget_match == 100:
                reasons.append("💰 Under Target Budget")
            if prod.rating >= 4.6:
                reasons.append(f"⭐ Highly Rated ({prod.rating}/5.0)")
            if return_risk < 10:
                reasons.append("🛡️ Low Return Risk (9%)")

            prod_schema = ProductSchema(
                id=prod.id,
                name=prod.name,
                category=prod.category,
                brand=prod.brand,
                price=prod.price,
                original_price=prod.original_price,
                discount=prod.discount,
                rating=prod.rating,
                reviews=prod.reviews,
                stock=prod.stock,
                specs=prod.specs,
                features=prod.features,
                use_cases=prod.use_cases,
                return_rate=prod.return_rate,
                margin=prod.margin,
                delivery_time=prod.delivery_time,
                sustainability_score=prod.sustainability_score,
                readiness_score=prod.readiness_score,
                readiness_breakdown=prod.readiness_breakdown,
                image_url=prod.image_url
            )

            rec = ProductRecommendation(
                product=prod_schema,
                ai_match_score=composite_score,
                budget_match_pct=budget_match,
                feature_match_pct=feature_match,
                goal_match_pct=goal_match,
                purchase_probability_pct=purchase_prob,
                return_risk_pct=return_risk,
                reasons=reasons
            )
            recommendations.append(rec)

        # Sort descending by composite AI Match Score
        recommendations.sort(key=lambda x: x.ai_match_score, reverse=True)
        return recommendations

recommendation_service = RecommendationService()

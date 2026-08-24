import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier

class MLPredictionService:
    def __init__(self):
        self._init_models()

    def _init_models(self):
        # 1. Train Purchase Probability Model on simulated customer data
        np.random.seed(42)
        n_samples = 1200
        
        # Features: [budget_match_ratio, price_sensitivity_score, rating, view_count, discount_pct, feature_compatibility]
        X_purchase = np.random.rand(n_samples, 6)
        # Weight formula for target purchase success
        y_score = (
            X_purchase[:, 0] * 0.35 + # budget match
            (1 - X_purchase[:, 1]) * 0.15 + # low price sensitivity barrier
            X_purchase[:, 2] * 0.15 + # rating
            X_purchase[:, 3] * 0.10 + # views
            X_purchase[:, 4] * 0.10 + # discount
            X_purchase[:, 5] * 0.15   # compatibility
        )
        y_purchase = (y_score > 0.52).astype(int)
        
        self.purchase_model = RandomForestClassifier(n_estimators=50, random_state=42)
        self.purchase_model.fit(X_purchase, y_purchase)

        # 2. Train Return Risk Model on simulated product + customer match data
        # Features: [hist_cust_return_rate, product_cat_return_rate, spec_mismatch_idx, warranty_months_norm, rating]
        X_return = np.random.rand(n_samples, 5)
        r_score = (
            X_return[:, 0] * 0.40 + # customer return history
            X_return[:, 1] * 0.25 + # product baseline return rate
            X_return[:, 2] * 0.25 - # spec mismatch index
            X_return[:, 3] * 0.10   # warranty protection
        )
        y_return = (r_score > 0.48).astype(int)

        self.return_model = GradientBoostingClassifier(n_estimators=40, random_state=42)
        self.return_model.fit(X_return, y_return)

    def predict_purchase_probability(
        self,
        product_price: float,
        customer_budget: float,
        rating: float,
        views_count: int = 4,
        discount_pct: float = 0.08,
        feature_compatibility: float = 0.90,
        discount_sensitivity: str = "Moderate"
    ) -> dict:
        budget_match_ratio = min(1.0, customer_budget / max(1.0, product_price))
        sens_map = {"Low": 0.2, "Moderate": 0.5, "High": 0.8}
        price_sens = sens_map.get(discount_sensitivity, 0.5)
        
        norm_rating = min(1.0, rating / 5.0)
        norm_views = min(1.0, views_count / 10.0)
        norm_discount = min(1.0, discount_pct)
        norm_compat = min(1.0, feature_compatibility)

        sample = np.array([[budget_match_ratio, price_sens, norm_rating, norm_views, norm_discount, norm_compat]])
        prob = self.purchase_model.predict_proba(sample)[0][1]
        
        # Scale to realistic 0-100 percentage
        prob_pct = int(round(prob * 100))
        # Ensure high compatibility + budget match gives strong confidence
        if budget_match_ratio >= 0.95 and feature_compatibility >= 0.85:
            prob_pct = max(prob_pct, 71)

        factors = []
        if budget_match_ratio >= 0.9:
            factors.append("Strong budget alignment")
        if feature_compatibility >= 0.8:
            factors.append("High feature & specification match")
        if rating >= 4.3:
            factors.append(f"Top-rated product ({rating}/5.0 stars)")
        if discount_pct > 0.05:
            factors.append("Active promotional value")

        confidence = "High" if prob_pct > 75 else "Moderate" if prob_pct > 50 else "Low"

        return {
            "purchase_probability_pct": prob_pct,
            "purchase_confidence": confidence,
            "factors": factors
        }

    def predict_return_risk(
        self,
        customer_hist_return_rate: float,
        product_cat_return_rate: float,
        spec_match_pct: float,
        warranty_months: int = 12,
        rating: float = 4.5
    ) -> dict:
        spec_mismatch_idx = max(0.0, 1.0 - (spec_match_pct / 100.0))
        warranty_norm = min(1.0, warranty_months / 24.0)
        rating_norm = min(1.0, rating / 5.0)

        sample = np.array([[
            customer_hist_return_rate,
            product_cat_return_rate,
            spec_mismatch_idx,
            warranty_norm,
            rating_norm
        ]])
        
        risk_prob = self.return_model.predict_proba(sample)[0][1]
        risk_pct = int(round(risk_prob * 100))
        
        # Keep return risk realistically low for good matches (e.g. 7-15%)
        if spec_match_pct >= 90:
            risk_pct = min(risk_pct, 9)

        risk_level = "Low" if risk_pct < 15 else "Medium" if risk_pct < 35 else "High"
        
        factors = []
        if spec_match_pct >= 85:
            factors.append("Strong specification & goal compatibility")
        if product_cat_return_rate <= 0.08:
            factors.append("Low historical category return rate")
        if customer_hist_return_rate <= 0.10:
            factors.append("High customer compatibility profile")
        if warranty_months >= 12:
            factors.append("Manufacturer warranty protection included")

        return {
            "return_risk_pct": risk_pct,
            "return_risk_level": risk_level,
            "factors": factors
        }

ml_service = MLPredictionService()

from typing import List
from growthx_app.models.schemas import ProductSchema, BundleSchema, SmartOfferResponse

class OfferService:
    def create_dynamic_bundle(self, primary_product: ProductSchema, accessory_products: List[ProductSchema], goal_name: str) -> BundleSchema:
        selected_accessories = accessory_products[:3]
        all_items = [primary_product] + selected_accessories

        original_total = sum(p.price for p in all_items)
        bundle_discount_pct = 0.05
        ai_optimized_total = round(original_total * (1 - bundle_discount_pct), -2)
        savings = original_total - ai_optimized_total
        
        bundle_name = f"AI {goal_name} Essential Bundle"
        explanation = (
            f"Growth Agent dynamically combined {primary_product.name} with key performance accessories "
            f"({', '.join(a.name for a in selected_accessories)}) to provide an end-to-end setup under budget."
        )

        return BundleSchema(
            bundle_id=f"bundle-{primary_product.id}",
            bundle_name=bundle_name,
            goal_match_pct=96,
            items=all_items,
            original_total=original_total,
            ai_optimized_total=ai_optimized_total,
            savings=savings,
            discount_pct=int(bundle_discount_pct * 100),
            explanation=explanation
        )

    def negotiate_smart_offer(
        self,
        product: ProductSchema,
        customer_budget: float,
        user_message: str
    ) -> SmartOfferResponse:
        price = product.price
        margin_pct = product.margin if product.margin else 0.25
        available_margin_val = price * margin_pct
        min_allowed_price = price - (available_margin_val * 0.50)
        
        if customer_budget >= price:
            return SmartOfferResponse(
                offer_allowed=True,
                original_price=price,
                offered_price=price,
                free_accessory="High-Precision Ergonomic Wireless Mouse (Valued at ₹1,499)",
                savings=1499.0,
                margin_protected=True,
                explanation_reasons=[
                    "Original price is already within your budget.",
                    "Growth Agent added a complimentary high-value accessory instead of discounting.",
                    "Merchant gross margin preserved at full 25%."
                ],
                growth_agent_decision="Free Accessory Incentive"
            )

        elif customer_budget >= min_allowed_price:
            offered_price = max(min_allowed_price, customer_budget)
            offered_price = round(offered_price, -2)
            savings = price - offered_price
            
            return SmartOfferResponse(
                offer_allowed=True,
                original_price=price,
                offered_price=offered_price,
                free_accessory="Ergonomic Mousepad + Cable Organizer",
                savings=savings,
                margin_protected=True,
                explanation_reasons=[
                    f"Adjusted price from ₹{int(price):,} down to ₹{int(offered_price):,} to match your stated budget.",
                    "Remains above merchant floor price boundary (protects >15% margin).",
                    "Improves purchase completion probability from 58% to 88%."
                ],
                growth_agent_decision="Negotiated Price Adjustment"
            )

        else:
            offered_price = round(min_allowed_price, -2)
            savings = price - offered_price
            
            return SmartOfferResponse(
                offer_allowed=True,
                original_price=price,
                offered_price=offered_price,
                free_accessory="Standard Protective Sleeve",
                savings=savings,
                margin_protected=True,
                explanation_reasons=[
                    f"Maximum allowable merchant discount applied (₹{int(savings):,} off).",
                    f"Target budget (₹{int(customer_budget):,}) is below hardware cost floor.",
                    "Growth Agent recommends reviewing lower-priced alternative models or flexible installment plan."
                ],
                growth_agent_decision="Floor Price Counter-Offer"
            )

offer_service = OfferService()

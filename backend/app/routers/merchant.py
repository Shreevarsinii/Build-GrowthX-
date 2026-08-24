from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.db_models import Product
from app.models.schemas import MerchantDashboardMetrics, GrowthOpportunityItem, ProductSchema
from app.services.analytics_service import analytics_service

router = APIRouter(prefix="/merchant", tags=["Merchant"])

@router.get("/dashboard", response_model=MerchantDashboardMetrics)
def get_merchant_dashboard(db: Session = Depends(get_db)):
    """Fetch high-level merchant metrics & revenue analytics"""
    return analytics_service.get_merchant_metrics(db)

@router.get("/opportunities", response_model=List[GrowthOpportunityItem])
def get_growth_opportunities():
    """Fetch AI Growth Opportunities"""
    return analytics_service.get_growth_opportunities()

@router.get("/readiness", response_model=List[ProductSchema])
def get_product_readiness(db: Session = Depends(get_db)):
    """Fetch products with AI Product Readiness Scores & Catalog Optimization Recommendations"""
    products = db.query(Product).order_by(Product.readiness_score.asc()).all()
    result = []
    for p in products:
        result.append(ProductSchema(
            id=p.id,
            name=p.name,
            category=p.category,
            brand=p.brand,
            price=p.price,
            original_price=p.original_price,
            discount=p.discount,
            rating=p.rating,
            reviews=p.reviews,
            stock=p.stock,
            specs=p.specs,
            features=p.features,
            use_cases=p.use_cases,
            return_rate=p.return_rate,
            margin=p.margin,
            delivery_time=p.delivery_time,
            sustainability_score=p.sustainability_score,
            readiness_score=p.readiness_score,
            readiness_breakdown=p.readiness_breakdown,
            image_url=p.image_url
        ))
    return result

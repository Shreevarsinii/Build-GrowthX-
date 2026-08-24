from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.db_models import Product
from app.models.schemas import (
    CustomerGoalRequest, FullDecisionTraceResponse, ProductSchema,
    ProductRecommendation, SmartOfferRequest, SmartOfferResponse
)
from app.services.agent_service import agent_orchestrator
from app.services.recommendation_service import recommendation_service
from app.services.offer_service import offer_service
from app.services.ai_service import ai_service

router = APIRouter(prefix="/shopping", tags=["Shopping"])

@router.post("/analyze-goal", response_model=FullDecisionTraceResponse)
def analyze_goal(req: CustomerGoalRequest, db: Session = Depends(get_db)):
    """Goal Agent + Multi-Agent Execution Pipeline"""
    return agent_orchestrator.process_customer_goal(req, db)

@router.get("/products", response_model=List[ProductSchema])
def get_products(category: Optional[str] = None, db: Session = Depends(get_db)):
    """Fetch product catalog"""
    query = db.query(Product)
    if category:
        query = query.filter(Product.category == category)
    products = query.all()
    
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

@router.post("/negotiate-offer", response_model=SmartOfferResponse)
def negotiate_offer(req: SmartOfferRequest, db: Session = Depends(get_db)):
    """AI Negotiator endpoint"""
    prod = db.query(Product).filter(Product.id == req.product_id).first()
    if not prod:
        raise HTTPException(status_code=404, detail="Product not found")
        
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
        image_url=prod.image_url
    )
    
    return offer_service.negotiate_smart_offer(
        product=prod_schema,
        customer_budget=req.customer_budget,
        user_message=req.user_message
    )

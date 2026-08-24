import json
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, ForeignKey, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

Base = declarative_base()

class Product(Base):
    __tablename__ = "products"
    
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    brand = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    original_price = Column(Float, nullable=False)
    discount = Column(Float, default=0.0)
    rating = Column(Float, default=4.5)
    reviews = Column(Integer, default=120)
    stock = Column(Integer, default=50)
    specs_json = Column(Text, default="{}")
    features_json = Column(Text, default="[]")
    use_cases_json = Column(Text, default="[]")
    return_rate = Column(Float, default=0.05)
    margin = Column(Float, default=0.25) # e.g. 25%
    delivery_time = Column(String, default="2-3 Days")
    sustainability_score = Column(Integer, default=85)
    readiness_score = Column(Integer, default=86)
    readiness_breakdown_json = Column(Text, default="{}")
    image_url = Column(String, default="")

    @property
    def specs(self):
        return json.loads(self.specs_json) if self.specs_json else {}

    @property
    def features(self):
        return json.loads(self.features_json) if self.features_json else []

    @property
    def use_cases(self):
        return json.loads(self.use_cases_json) if self.use_cases_json else []
        
    @property
    def readiness_breakdown(self):
        return json.loads(self.readiness_breakdown_json) if self.readiness_breakdown_json else {}


class Customer(Base):
    __tablename__ = "customers"
    
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    customer_type = Column(String, default="Student") # Student, Professional, Creator, Gamer
    budget_preference = Column(Float, default=80000.0)
    tech_savviness = Column(String, default="High")
    historical_return_rate = Column(Float, default=0.06)
    discount_sensitivity = Column(String, default="Moderate") # Low, Moderate, High
    created_at = Column(DateTime, default=datetime.utcnow)


class Transaction(Base):
    __tablename__ = "transactions"
    
    id = Column(String, primary_key=True)
    customer_id = Column(String, ForeignKey("customers.id"))
    product_ids_json = Column(Text, nullable=False)
    total_amount = Column(Float, nullable=False)
    original_amount = Column(Float, nullable=False)
    savings = Column(Float, default=0.0)
    is_ai_assisted = Column(Boolean, default=True)
    bundle_name = Column(String, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="Completed")


class CustomerEvent(Base):
    __tablename__ = "customer_events"
    
    id = Column(String, primary_key=True)
    customer_id = Column(String, nullable=False)
    session_id = Column(String, nullable=False)
    event_type = Column(String, nullable=False) # view_product, compare_specs, add_to_cart, remove_from_cart, ask_discount, checkout_start, checkout_complete
    product_id = Column(String, nullable=True)
    metadata_json = Column(Text, default="{}")
    timestamp = Column(DateTime, default=datetime.utcnow)


class AiDecision(Base):
    __tablename__ = "ai_decisions"
    
    id = Column(String, primary_key=True)
    session_id = Column(String, nullable=False)
    customer_id = Column(String, nullable=True)
    customer_goal = Column(Text, nullable=False)
    extracted_intent_json = Column(Text, default="{}")
    recommended_product_ids_json = Column(Text, default="[]")
    purchase_probability = Column(Float, default=0.0)
    return_risk = Column(Float, default=0.0)
    growth_action = Column(String, nullable=False) # Dynamic Bundle, Alternative, Incentive, No Intervention
    trust_explanation_json = Column(Text, default="{}")
    approved_by_user = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

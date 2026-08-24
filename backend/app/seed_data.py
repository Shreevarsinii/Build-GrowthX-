import json
import random

from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.models.db_models import Product, Customer, Transaction, CustomerEvent, AiDecision

PRODUCTS_DATA = [
    # LAPTOPS
    {
        "id": "lap-01",
        "name": "Apex AI-Pro Workstation 16",
        "category": "Laptops",
        "brand": "ApexTech",
        "price": 74900.0,
        "original_price": 79900.0,
        "discount": 0.06,
        "rating": 4.8,
        "reviews": 340,
        "stock": 42,
        "specs": {"Processor": "Intel Core i7-14700H", "RAM": "16 GB DDR5", "GPU": "NVIDIA RTX 4060 8GB", "Storage": "1 TB NVMe SSD", "Display": "16\" 165Hz QHD+"},
        "features": ["16GB High-Speed RAM", "NVIDIA Tensor Cores for AI/ML", "Dual Fan Cooling Architecture", "Thunderbolt 4 Ports"],
        "use_cases": ["Programming + Machine Learning", "Deep Learning", "4K Video Editing"],
        "return_rate": 0.05,
        "margin": 0.28,
        "delivery_time": "1-2 Days",
        "sustainability_score": 92,
        "readiness_score": 94,
        "readiness_breakdown": {"Description Quality": 96, "Specification Completeness": 94, "Attribute Clarity": 95, "Compatibility Info": 90, "Review Evidence": 95},
        "image_url": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500"
    },
    {
        "id": "lap-02",
        "name": "NeuralBook Studio M3 Pro",
        "category": "Laptops",
        "brand": "NeuralCraft",
        "price": 79900.0,
        "original_price": 84900.0,
        "discount": 0.06,
        "rating": 4.9,
        "reviews": 512,
        "stock": 25,
        "specs": {"Processor": "Apple M3 Pro 11-Core", "RAM": "18 GB Unified", "GPU": "14-Core GPU / Neural Engine", "Storage": "512 GB SSD", "Display": "14.2\" Liquid Retina XDR"},
        "features": ["18-Core Neural Engine for ML Inference", "18-Hour Battery Life", "ProRes Video Engine", "Liquid Retina Display"],
        "use_cases": ["Machine Learning & Data Science", "Creative Design", "Full Stack Development"],
        "return_rate": 0.03,
        "margin": 0.22,
        "delivery_time": "2 Days",
        "sustainability_score": 95,
        "readiness_score": 98,
        "readiness_breakdown": {"Description Quality": 99, "Specification Completeness": 98, "Attribute Clarity": 97, "Compatibility Info": 96, "Review Evidence": 99},
        "image_url": "https://images.unsplash.com/photo-1611186871348-b1ce696e52c9?w=500"
    },
    {
        "id": "lap-03",
        "name": "Legion AI Vector 15",
        "category": "Laptops",
        "brand": "Legion",
        "price": 68500.0,
        "original_price": 72000.0,
        "discount": 0.05,
        "rating": 4.6,
        "reviews": 189,
        "stock": 30,
        "specs": {"Processor": "AMD Ryzen 7 7840HS", "RAM": "16 GB DDR5", "GPU": "NVIDIA RTX 4050 6GB", "Storage": "512 GB SSD", "Display": "15.6\" 144Hz FHD"},
        "features": ["Ryzen AI Engine", "RTX Ray Tracing & DLSS 3.5", "Legion Coldfront Cooling", "RGB Backlit Keyboard"],
        "use_cases": ["AI Coding", "AAA Gaming", "Student Workstation"],
        "return_rate": 0.06,
        "margin": 0.24,
        "delivery_time": "2-3 Days",
        "sustainability_score": 86,
        "readiness_score": 88,
        "readiness_breakdown": {"Description Quality": 90, "Specification Completeness": 87, "Attribute Clarity": 89, "Compatibility Info": 84, "Review Evidence": 91},
        "image_url": "https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=500"
    },
    {
        "id": "lap-04",
        "name": "UltraBlade Slim AI 14",
        "category": "Laptops",
        "brand": "UltraTech",
        "price": 54900.0,
        "original_price": 59900.0,
        "discount": 0.08,
        "rating": 4.5,
        "reviews": 210,
        "stock": 55,
        "specs": {"Processor": "Intel Core Ultra 5 125H", "RAM": "16 GB LPDDR5X", "GPU": "Intel Arc Graphics (NPU)", "Storage": "512 GB SSD", "Display": "14\" OLED 2.8K"},
        "features": ["Integrated NPU for On-Device AI", "Ultra Lightweight 1.2kg", "OLED Color Accuracy", "All-Day Battery"],
        "use_cases": ["Student Productivity", "Web Development", "Travel Coding"],
        "return_rate": 0.04,
        "margin": 0.26,
        "delivery_time": "1-2 Days",
        "sustainability_score": 90,
        "readiness_score": 89,
        "readiness_breakdown": {"Description Quality": 91, "Specification Completeness": 88, "Attribute Clarity": 90, "Compatibility Info": 85, "Review Evidence": 92},
        "image_url": "https://images.unsplash.com/photo-1541807084-5c52b6b3adef?w=500"
    },
    
    # MONITORS
    {
        "id": "mon-01",
        "name": "VisionPro 27 UHD 4K ColorMaster",
        "category": "Monitors",
        "brand": "VisionPro",
        "price": 28900.0,
        "original_price": 32900.0,
        "discount": 0.12,
        "rating": 4.7,
        "reviews": 165,
        "stock": 35,
        "specs": {"Resolution": "3840x2160 4K UHD", "Panel": "IPS 10-Bit", "Color Gamut": "99% DCI-P3 / 100% sRGB", "Ports": "USB-C 90W PD, HDMI 2.1, DP 1.4"},
        "features": ["Hardware Color Calibration", "90W USB-C Single Cable Laptop Dock", "Ergonomic Height/Pivot Stand", "HDR 400"],
        "use_cases": ["Dual-Screen ML Coding", "Color Grading & Design", "Productivity"],
        "return_rate": 0.04,
        "margin": 0.30,
        "delivery_time": "2 Days",
        "sustainability_score": 88,
        "readiness_score": 92,
        "readiness_breakdown": {"Description Quality": 94, "Specification Completeness": 92, "Attribute Clarity": 93, "Compatibility Info": 89, "Review Evidence": 93},
        "image_url": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500"
    },
    {
        "id": "mon-02",
        "name": "Curved Ultrawide AI-Desk 34\"",
        "category": "Monitors",
        "brand": "VisionPro",
        "price": 39500.0,
        "original_price": 44000.0,
        "discount": 0.10,
        "rating": 4.8,
        "reviews": 98,
        "stock": 18,
        "specs": {"Resolution": "3440x1440 WQHD", "Curvature": "1500R", "Refresh": "144Hz", "Ports": "DP, HDMI 2.0, USB Hub"},
        "features": ["Ultrawide Multitasking Canvas", "Picture-in-Picture Mode", "Eye-Care Low Blue Light Filter"],
        "use_cases": ["Data Analytics & ML Dashboards", "Financial Trading", "Immersive Gaming"],
        "return_rate": 0.05,
        "margin": 0.28,
        "delivery_time": "3 Days",
        "sustainability_score": 85,
        "readiness_score": 90,
        "readiness_breakdown": {"Description Quality": 92, "Specification Completeness": 90, "Attribute Clarity": 91, "Compatibility Info": 87, "Review Evidence": 90},
        "image_url": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=500"
    },

    # ACCESSORIES
    {
        "id": "acc-01",
        "name": "FrostStorm IcePad RGB Laptop Cooler",
        "category": "Accessories",
        "brand": "FrostTech",
        "price": 2490.0,
        "original_price": 3200.0,
        "discount": 0.22,
        "rating": 4.6,
        "reviews": 420,
        "stock": 120,
        "specs": {"Fans": "6 High-Speed Silent Turbines", "Speed": "2400 RPM", "USB": "Dual USB Pass-Through"},
        "features": ["Lowers Thermal Throttling by 14°C during ML Training", "Ergonomic Height Angles", "Silent Operation"],
        "use_cases": ["Heavy GPU Workloads", "Long ML Model Training", "Gaming Thermal Shield"],
        "return_rate": 0.02,
        "margin": 0.40,
        "delivery_time": "1 Day",
        "sustainability_score": 82,
        "readiness_score": 86,
        "readiness_breakdown": {"Description Quality": 88, "Specification Completeness": 85, "Attribute Clarity": 87, "Compatibility Info": 83, "Review Evidence": 88},
        "image_url": "https://images.unsplash.com/photo-1616588589676-62b3bd4ff6d2?w=500"
    },
    {
        "id": "acc-02",
        "name": "Precision Master Wireless Mouse MX",
        "category": "Accessories",
        "brand": "LogiTech",
        "price": 3890.0,
        "original_price": 4500.0,
        "discount": 0.13,
        "rating": 4.9,
        "reviews": 890,
        "stock": 200,
        "specs": {"DPI": "8000 Darkfield Sensor", "Battery": "70 Days Charge", "Connectivity": "Bluetooth + 2.4GHz Logi Bolt"},
        "features": ["MagSpeed Electromagnetic Scroll", "Multi-Device Switching", "Customizable Gestures"],
        "use_cases": ["Daily Coding", "Precision Editing", "Productivity"],
        "return_rate": 0.01,
        "margin": 0.35,
        "delivery_time": "1 Day",
        "sustainability_score": 91,
        "readiness_score": 96,
        "readiness_breakdown": {"Description Quality": 98, "Specification Completeness": 96, "Attribute Clarity": 97, "Compatibility Info": 94, "Review Evidence": 97},
        "image_url": "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=500"
    },
    {
        "id": "acc-03",
        "name": "Velocity extreme 1TB External NVMe SSD",
        "category": "Accessories",
        "brand": "Velocity",
        "price": 6490.0,
        "original_price": 7990.0,
        "discount": 0.18,
        "rating": 4.8,
        "reviews": 310,
        "stock": 85,
        "specs": {"Read Speed": "2000 MB/s", "Write Speed": "1900 MB/s", "Interface": "USB 3.2 Gen 2x2 Type-C"},
        "features": ["Rugged Shockproof Aluminum Enclosure", "AES 256-Bit Hardware Encryption", "Pocket Size"],
        "use_cases": ["Storing Large ML Datasets", "4K Raw Video Storage", "High-Speed Backup"],
        "return_rate": 0.02,
        "margin": 0.32,
        "delivery_time": "1 Day",
        "sustainability_score": 87,
        "readiness_score": 93,
        "readiness_breakdown": {"Description Quality": 95, "Specification Completeness": 93, "Attribute Clarity": 94, "Compatibility Info": 90, "Review Evidence": 94},
        "image_url": "https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=500"
    },

    # HEADPHONES
    {
        "id": "aud-01",
        "name": "AcousticPro ANC 75 Noise-Cancelling Headphones",
        "category": "Headphones",
        "brand": "AcousticSound",
        "price": 14900.0,
        "original_price": 17900.0,
        "discount": 0.16,
        "rating": 4.7,
        "reviews": 450,
        "stock": 60,
        "specs": {"ANC": "Hybrid Active Noise Cancellation 40dB", "Battery": "40 Hours", "Codec": "LDAC / AAC / SBC"},
        "features": ["Deep Focus Noise Cancellation for Coding", "Multipoint Bluetooth pairing", "Ultra Soft Memory Foam Cushions"],
        "use_cases": ["Deep Work Coding", "Remote Meetings", "Travel & Commute"],
        "return_rate": 0.04,
        "margin": 0.32,
        "delivery_time": "1-2 Days",
        "sustainability_score": 89,
        "readiness_score": 91,
        "readiness_breakdown": {"Description Quality": 93, "Specification Completeness": 91, "Attribute Clarity": 92, "Compatibility Info": 88, "Review Evidence": 92},
        "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500"
    },

    # SMARTPHONES
    {
        "id": "pho-01",
        "name": "Galaxy AI Ultra Pro 5G",
        "category": "Smartphones",
        "brand": "Samsung",
        "price": 69900.0,
        "original_price": 75900.0,
        "discount": 0.08,
        "rating": 4.8,
        "reviews": 620,
        "stock": 30,
        "specs": {"Processor": "Snapdragon 8 Gen 3 for Galaxy", "RAM": "12 GB", "Storage": "256 GB", "Camera": "200 MP AI Quad Camera"},
        "features": ["Live Call AI Translation", "Circle to Search AI", "Titanium Armor Frame"],
        "use_cases": ["Mobile AI Testing", "Photography", "Business"],
        "return_rate": 0.05,
        "margin": 0.20,
        "delivery_time": "1 Day",
        "sustainability_score": 90,
        "readiness_score": 95,
        "readiness_breakdown": {"Description Quality": 97, "Specification Completeness": 95, "Attribute Clarity": 96, "Compatibility Info": 92, "Review Evidence": 96},
        "image_url": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500"
    }
]

def seed_database(db: Session):
    # Seed Products
    existing_prods = db.query(Product).count()
    if existing_prods == 0:
        for pdata in PRODUCTS_DATA:
            p = Product(
                id=pdata["id"],
                name=pdata["name"],
                category=pdata["category"],
                brand=pdata["brand"],
                price=pdata["price"],
                original_price=pdata["original_price"],
                discount=pdata["discount"],
                rating=pdata["rating"],
                reviews=pdata["reviews"],
                stock=pdata["stock"],
                specs_json=json.dumps(pdata["specs"]),
                features_json=json.dumps(pdata["features"]),
                use_cases_json=json.dumps(pdata["use_cases"]),
                return_rate=pdata["return_rate"],
                margin=pdata["margin"],
                delivery_time=pdata["delivery_time"],
                sustainability_score=pdata["sustainability_score"],
                readiness_score=pdata["readiness_score"],
                readiness_breakdown_json=json.dumps(pdata["readiness_breakdown"]),
                image_url=pdata["image_url"]
            )
            db.add(p)

    # Seed Customers
    existing_custs = db.query(Customer).count()
    if existing_custs == 0:
        names = ["Aarav Sharma", "Priya Patel", "Rohan Gupta", "Sneha Rao", "Vikram Malhotra", "Ananya Verma", "Karan Singh", "Neha Joshi"]
        types = ["Student", "Professional", "Creator", "Gamer"]
        for i in range(1, 101):
            name = f"{random.choice(names)} {i}"
            ctype = random.choice(types)
            c = Customer(
                id=f"cust-{100+i}",
                name=name,
                email=f"user{i}@example.com",
                customer_type=ctype,
                budget_preference=random.choice([60000.0, 80000.0, 100000.0, 120000.0]),
                tech_savviness=random.choice(["High", "Moderate"]),
                historical_return_rate=round(random.uniform(0.02, 0.08), 2),
                discount_sensitivity=random.choice(["Low", "Moderate", "High"])
            )
            db.add(c)

    # Seed Transactions
    existing_tx = db.query(Transaction).count()
    if existing_tx == 0:
        for i in range(1, 501):
            total = random.choice([74900.0, 78900.0, 82400.0, 28900.0, 14900.0, 64900.0])
            savings = round(total * 0.06, 2)
            tx = Transaction(
                id=f"tx-{500+i}",
                customer_id=f"cust-{random.randint(101, 199)}",
                product_ids_json=json.dumps(["lap-01", "acc-01", "acc-02"]),
                total_amount=total - savings,
                original_amount=total,
                savings=savings,
                is_ai_assisted=True if random.random() < 0.78 else False,
                bundle_name="AI Workstation Essential Bundle" if random.random() < 0.6 else None,
                status="Completed",
                timestamp=datetime.utcnow() - timedelta(days=random.randint(0, 30))
            )
            db.add(tx)

    # Seed Customer Events
    existing_ev = db.query(CustomerEvent).count()
    if existing_ev == 0:
        event_types = ["view_product", "compare_specs", "add_to_cart", "ask_discount", "checkout_complete"]
        for i in range(1, 1001):
            ev = CustomerEvent(
                id=f"ev-{1000+i}",
                customer_id=f"cust-{random.randint(101, 199)}",
                session_id=f"sess-{random.randint(10, 99)}",
                event_type=random.choice(event_types),
                product_id=random.choice(["lap-01", "lap-02", "mon-01", "acc-01"]),
                metadata_json=json.dumps({"intent": "AI/ML Workstation"}),
                timestamp=datetime.utcnow() - timedelta(hours=random.randint(1, 100))
            )
            db.add(ev)

    # Seed AI Decisions
    existing_dec = db.query(AiDecision).count()
    if existing_dec == 0:
        actions = ["Dynamic Bundle", "Free Accessory Incentive", "Negotiated Price Adjustment", "No Intervention"]
        for i in range(1, 301):
            dec = AiDecision(
                id=f"dec-seed-{300+i}",
                session_id=f"sess-seed-{i}",
                customer_id=f"cust-{random.randint(101, 199)}",
                customer_goal="Build an AI/ML workstation under ₹80,000",
                extracted_intent_json=json.dumps({"goal": "AI/ML Workstation", "budget": 80000.0}),
                recommended_product_ids_json=json.dumps(["lap-01", "acc-01"]),
                purchase_probability=random.randint(68, 92),
                return_risk=random.randint(4, 12),
                growth_action=random.choice(actions),
                trust_explanation_json=json.dumps({"why_product": ["Matched ML workload"]}),
                approved_by_user=True if random.random() < 0.85 else False,
                timestamp=datetime.utcnow() - timedelta(hours=random.randint(1, 200))
            )
            db.add(dec)

    db.commit()

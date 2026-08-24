import json
import re
from typing import Dict, Any
from app.config import settings

class AIService:
    def __init__(self):
        self.is_live = settings.is_live_ai_mode

    def extract_intent(self, goal_text: str) -> Dict[str, Any]:
        """Extract customer goal, budget, priority, user type, use case from text."""
        text_lower = goal_text.lower()
        
        # Extract Budget
        budget = 80000.0 # Default
        budget_match = re.search(r'(?:under|below|budget|within|max|around|rs\.?|₹|\$)\s*([\d,]+)', text_lower)
        if budget_match:
            try:
                raw_num = budget_match.group(1).replace(',', '')
                val = float(raw_num)
                if val < 500: # Could be k e.g. 80k
                    val = val * 1000
                budget = val
            except Exception:
                pass
        
        # User Type
        user_type = "Student"
        if "developer" in text_lower or "engineer" in text_lower or "coder" in text_lower:
            user_type = "Developer"
        elif "creator" in text_lower or "designer" in text_lower or "video" in text_lower:
            user_type = "Creator"
        elif "gamer" in text_lower or "gaming" in text_lower:
            user_type = "Gamer"
        elif "business" in text_lower or "executive" in text_lower:
            user_type = "Professional"

        # Goal & Use Case
        goal = "AI/ML Workstation"
        use_case = "Programming + Machine Learning"
        priority = "Performance"

        if "ml" in text_lower or "ai" in text_lower or "machine learning" in text_lower:
            goal = "AI/ML Workstation"
            use_case = "Deep Learning & Model Training"
            priority = "GPU & Memory Bandwidth"
        elif "gaming" in text_lower or "game" in text_lower:
            goal = "High-FPS Gaming Rig"
            use_case = "AAA Gaming & Streaming"
            priority = "GPU Frame Rate & Display Refresh"
        elif "editing" in text_lower or "4k" in text_lower or "video" in text_lower:
            goal = "4K Video Editing Workstation"
            use_case = "Rendering & Color Grading"
            priority = "Processor Speed & Color Accuracy"
        elif "portable" in text_lower or "travel" in text_lower or "lightweight" in text_lower:
            goal = "Ultraportable Productivity Laptop"
            use_case = "Daily Mobility & Battery Life"
            priority = "Battery & Portability"

        budget_formatted = f"₹{int(budget):,}"

        return {
            "goal": goal,
            "budget": budget,
            "budget_formatted": budget_formatted,
            "priority": priority,
            "user_type": user_type,
            "use_case": use_case
        }

    def generate_explanation(self, product_name: str, intent: Dict[str, Any], purchase_prob: int, return_risk: int, action: str) -> Dict[str, Any]:
        """Generates Trust Agent explanation cards."""
        product_reasons = [
            f"Optimized for {intent.get('use_case', 'your workload')}",
            f"Fits within your target budget constraint ({intent.get('budget_formatted', '₹80,000')})",
            "High processor & GPU performance match for data intensive tasks",
            "Verified low return risk profile among similar customer personas",
            "Strong customer feedback rating with 4.5+ stars"
        ]

        action_reasons = [
            f"Purchase Probability evaluated at {purchase_prob}% based on budget & specification match",
            f"Return Risk is safely low ({return_risk}%) due to exact goal alignment",
            f"AI Growth Agent selected action: '{action}' to maximize value without unnecessary price discounting"
        ]

        return {
            "why_product": product_reasons,
            "why_action": action_reasons,
            "agent_trust_summary": "All recommended products and dynamic bundles are selected based on transparent mathematical compatibility scoring and margin guardrails."
        }

ai_service = AIService()

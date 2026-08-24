# GrowthX — AI Agentic Commerce & Revenue Optimization Platform

> **"From Customer Intent to Intelligent Commerce."**
> *"An AI agent that doesn't just recommend. It decides, optimizes and acts."*

---

## 🚀 Overview

GrowthX is a polished, production-style **Agentic Commerce Platform** that connects a customer-side AI shopping agent with a merchant-side AI growth intelligence system.

Traditional e-commerce platforms force users to search by exact product names and apply rigid, non-personalized discounts. GrowthX transforms this paradigm by taking natural-language customer goals, extracting intent and budget constraints, predicting purchase likelihood and return risk using scikit-learn models, dynamically constructing optimal product bundles, negotiating smart offers, explaining every decision, and obtaining human approval before taking high-impact commerce actions.

---

## ✨ Key Innovations

1. **Goal-Based AI Shopping**: Customers express natural language goals (e.g. *"I am a student looking for an AI/ML laptop under ₹80,000"*) rather than searching by product keywords.
2. **Multi-Agent Architecture**:
   - **Goal Agent**: Extracts intent, budget, priority, user type, and hardware constraints.
   - **Product Agent**: Filters & searches product specifications across catalog database.
   - **Recommendation Agent**: Ranks products using a composite AI Match Score (`Score = Customer Match + Feature Match + Budget Match + Rating + Purchase Prob - Return Risk + Business Value`).
   - **Prediction Agent**: Executes scikit-learn Machine Learning models for real-time Purchase Probability and Return Risk inference.
   - **Growth Agent**: Evaluates revenue optimization strategies (No Intervention, Recommend Alternative, Dynamic Bundle, Small Incentive, Free Accessory).
   - **Trust Agent**: Builds explainability breakdowns ("Why this product?", "Why this action?") and enforces the Human Approval Layer.
3. **Dynamic Bundle Generator**: Dynamically constructs custom goal-aligned product bundles (e.g. Laptop + Cooling Pad + Wireless Mouse + External SSD) showing original vs. optimized price and total savings.
4. **Smart Offer AI Negotiator**: Interactive counter-offer negotiator that protects merchant gross margin while offering custom price adjustments or free accessory incentives within defined floor constraints.
5. **Human Approval Layer**: Responsible AI guardrail requiring explicit customer confirmation ("Approve", "Review", "Reject") before cart additions or purchases.
6. **Merchant Growth Intelligence**: Live analytics dashboard displaying Total Revenue (₹84.2L), Conversion Rate (11.8%), AI-assisted Conversions (684), Revenue Opportunities (₹12.6L), Average Order Value (₹6,420), Return Risk (9.8%), 7-Day Revenue Trend graphs, AI Product Readiness Scores, and Growth Opportunity Cards.
7. **Dual AI Engine**: Operates in **LIVE AI MODE** when LLM API keys (OpenAI / Gemini / Anthropic) are provided, and seamlessly falls back to high-fidelity deterministic ML rules in **DEMO AI MODE**.

---

## 📐 System Architecture

```text
+-----------------------------------------------------------------------------------+
|                                 GROWTHX FRONTEND                                  |
|                 React 18 + Tailwind CSS + Lucide Icons + Babel                    |
|                                                                                   |
|  +--------------------+  +-------------------+  +------------------------------+  |
|  | Landing Page &     |  | Customer Mode     |  | Merchant Dashboard           |  |
|  | Visual Flowchart   |  | - Goal Shopping   |  | - Growth & Revenue Analytics |  |
|  |                    |  | - Dynamic Bundles |  | - Product Readiness Scores   |  |
|  |                    |  | - Smart Offer AI  |  | - Growth Opportunities       |  |
|  +--------------------+  +-------------------+  +------------------------------+  |
+-----------------------------------------------------------------------------------+
                                         |
                                  REST API (JSON)
                                         |
+-----------------------------------------------------------------------------------+
|                                 FASTAPI BACKEND                                   |
|                                                                                   |
|  [Goal Agent] ----> [Product Agent] ----> [Recommendation & Prediction Agent]     |
|   Intent & Budget    Specs & Stock       Scikit-Learn ML Models (Purchase & Risk) |
|         |                  |                                |                     |
|         v                  v                                v                     |
|  [Trust Agent] <--------------------------------- [Growth Agent]                  |
|  Explain & Guardrail                              Dynamic Bundling & Offers       |
|                                                                                   |
|  +-------------------------------------+ +-------------------------------------+  |
|  | ML PREDICTION ENGINES               | | DATABASE & SEEDS                      |  |
|  | - Purchase Probability (scikit-learn)| | - SQLite / SQLAlchemy                 |  |
|  | - Return Risk Predictor (scikit-learn)| | - 50 Products | 100 Customers       |  |
|  | - AI Product Readiness Calculator   | | - 500 Orders | 1000 Events            |  |
|  +-------------------------------------+ +-------------------------------------+  |
+-----------------------------------------------------------------------------------+
```

---

## 🛠️ Tech Stack

- **Backend**: Python 3.13, FastAPI, uvicorn, SQLAlchemy, Pydantic, scikit-learn, pandas, numpy
- **Frontend**: React 18, Tailwind CSS, Lucide Icons, Babel
- **Database**: SQLite
- **Machine Learning**: RandomForestClassifier, GradientBoostingClassifier

---

## ⚡ Quick Start & Running the App

### 1. Launch Backend & Frontend Server
Navigate to `backend` directory and run `run.py`:

```bash
cd backend
py -3 run.py
```

The application will start on: **`http://127.0.0.1:8000`**

### 2. Open in Browser
Open your browser and navigate to:
**`http://127.0.0.1:8000`**

---

## 🚀 One-Click End-to-End Demo

Click the **`🚀 Run GrowthX Demo`** button in the sidebar or landing page. This will automatically execute the complete 9-step agentic workflow:

1. **Goal Input**: *"I am a student and want to build a basic AI/ML workstation under ₹80,000."*
2. **Goal Agent**: Extracts intent (Goal: AI/ML Workstation, Budget: ₹80,000, Priority: Performance, User: Student).
3. **Product Agent**: Searches catalog and filters specifications.
4. **Recommendation Agent**: Ranks products using composite AI Match Score (94/100).
5. **Prediction Agent**: Computes Purchase Probability (71%) and Return Risk (9%).
6. **Growth Agent**: Generates AI Essential Bundle saving ₹3,500.
7. **Trust Agent**: Builds explainability cards ("Why this product?", "Why this action?").
8. **Human Approval Modal**: Prompts for user confirmation before adding to cart.
9. **Merchant Analytics Update**: Increments AI-assisted conversion metrics in real-time.

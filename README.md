# 🛍️ Behaviora

**Behaviora** is an AI-powered retail intelligence platform that helps fashion retailers understand customer behavior, discover valuable customer segments, and predict what customers are likely to purchase next.

Built using real-world H&M retail transaction data, Behaviora transforms raw shopping activity into actionable insights that can help businesses make smarter marketing decisions and build stronger customer relationships.

---

## ✨ What Makes Behaviora Special?

Instead of simply showing what customers bought in the past, Behaviora helps answer two important questions:

- **What will customers buy next?** Predict which clothing categories each customer is likely to purchase within the next 30 days.
- **Who are your customers?** Automatically discover six meaningful customer groups based on their shopping behavior.

All of this is brought together in an interactive dashboard, making customer intelligence accessible and easy to explore.

---

## 🚀 Key Features

### 🎯 Smart Purchase Predictions
- Predicts customer repurchase probability across 17 clothing categories.
- Analyzes shopping behavior over the previous 180 days.
- Identifies potential buyers to support targeted marketing campaigns.
- Powered by optimized Machine Learning models.

### 👥 Intelligent Customer Segmentation

Behaviora organizes customers into six actionable personas:

| Customer Segment | Description |
|---|---|
| 💎 Core Loyalists | Frequent shoppers with diverse interests. |
| ⚡ Recent Burst | Customers showing a recent increase in shopping activity. |
| 🎯 Focused Online Regulars | Customers with strong preferences for specific categories. |
| 🌙 Lapsing Online Occasionals | Infrequent online shoppers who may need re-engagement. |
| 🏬 Store-Leaning Occasionals | Occasional shoppers who prefer physical stores. |
| 💤 Dormant | Customers with no purchases in the last 180 days. |

### 📊 Interactive Analytics Dashboard

Explore customer intelligence through a simple, interactive interface.

- Browse all 17 clothing categories.
- Discover the most promising potential buyers.
- Explore individual customer profiles.
- View purchase probabilities and shopping behavior.
- Understand customer segments and their characteristics.

### 🛡️ Reliable Predictions
- Carefully designed historical data analysis to prevent future information from influencing predictions.
- 15 carefully engineered behavioral and customer features.
- Evaluated using separate historical time periods.
- Optimized prediction thresholds for better performance.

---

## 📈 Performance & Results

Behaviora achieved strong results across both prediction and customer segmentation.

| Achievement | Result |
|---|---:|
| Best Model Weighted F1 | **84.33%** |
| Ensemble Weighted F1 | **84.28%** |
| Improvement from Feature Engineering | **+2.79%** |
| Customer Segments | **6** |
| Customers Analyzed | **36,049** |
| Category Coverage | **17** |
| Segmentation Agreement | **86.9%** |

**Machine Learning Models:** LightGBM, XGBoost, CatBoost, Random Forest, Extra Trees, and ensemble learning.

---

## 🧠 How It Works

Behaviora follows a straightforward pipeline that transforms transaction history into useful business insights.

1. **Data Collection:** Processes historical H&M shopping transactions.
2. **Behavior Analysis:** Studies purchase frequency, spending habits, recency, shopping channels, and customer preferences.
3. **Machine Learning:** Predicts future category purchases and identifies customer groups.
4. **Customer Intelligence:** Organizes predictions and customer profiles into a structured database.
5. **Deployment:** Makes everything accessible through a FastAPI backend and interactive dashboard.

---

## 🏗️ Built With

| Technology | Purpose |
|---|---|
| Python | Core development and data processing |
| Pandas & NumPy | Data analysis and feature engineering |
| Scikit-learn | Machine Learning and segmentation |
| LightGBM, XGBoost & CatBoost | Predictive modeling |
| FastAPI | Backend and REST API |
| SQLite | Customer data and prediction storage |
| HTML, CSS & JavaScript | Interactive dashboard |
| Docker | Containerization and deployment |

---

## 🔌 API Overview

Behaviora also provides REST API endpoints for accessing its intelligence features.

| Endpoint | Description |
|---|---|
| `GET /` | Interactive dashboard |
| `GET /health` | Application health check |
| `GET /api/categories` | Category-level purchase insights |
| `GET /api/categories/{cid}/customers` | Potential buyers for a category |
| `GET /api/customers/{customer_id}` | Individual customer profile |

---

## 👨‍💻 The Team

Built with teamwork and collaboration by:

- **Ahmad Hany**
- **Aly Eldin**
- **Mazen Ashraf**
- **Medhat Sameh**
- **Omar Mokhtar**

---

## 💡 Our Goal

We believe retail businesses shouldn't have to guess what their customers want.

**Behaviora turns shopping history into customer understanding — and customer understanding into smarter decisions.**


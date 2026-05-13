# 📊 Sales Performance Dashboard

> **E-commerce Sales Analysis | Python · SQL · Pandas · Matplotlib · Seaborn**  
> Analysed 50,000+ rows of sales data to surface revenue drivers, seasonal trends, and regional KPIs.

---

## 🔍 Overview

This project analyses a 50,000-row e-commerce sales dataset using **Python** and **SQL (SQLite)** to uncover:

- 📈 Monthly revenue trends
- 🗺️ Regional performance breakdown
- 🏷️ Top and underperforming product categories
- 🌡️ Seasonal revenue heatmap
- 💳 Payment method distribution
- 👥 Customer type segmentation

A multi-panel **interactive-style dashboard** (replicating Tableau KPIs) is generated as a high-resolution PNG.

---

## 📁 Project Structure

```
sales-performance-dashboard/
├── sales_dashboard.py       # Main analysis + dashboard script
├── generate_data.py         # Standalone data generator
├── requirements.txt
├── data/
│   └── sales_data.csv       # Auto-generated (50k rows)
└── output/
    └── sales_dashboard.png  # Dashboard output
```

---

## 🚀 Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/Iamaaryan0/sales-performance-dashboard.git
cd sales-performance-dashboard

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the dashboard
python sales_dashboard.py
```

The script will **auto-generate** the dataset, run SQL queries, and save the dashboard to `output/sales_dashboard.png`.

---

## 📊 Dashboard Preview

![Sales Dashboard](output/sales_dashboard.png)

---

## 🔑 Key Metrics

| Metric | Value |
|---|---|
| Dataset Size | 50,000 orders |
| Date Range | Jan 2022 – Dec 2024 |
| Regions | North, South, East, West, Central |
| Categories | 7 product categories |
| KPIs Tracked | Revenue, Orders, Avg Order Value, Unique Customers |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Python 3.10+** | Core analysis |
| **Pandas** | Data wrangling |
| **SQLite / SQL** | Aggregation queries |
| **Matplotlib** | Dashboard rendering |
| **Seaborn** | Heatmap visualization |
| **NumPy** | Numerical operations |

---

## 💡 Key Findings

- **Electronics** drives the highest revenue (~35% of total)
- **Q4** consistently shows peak revenue across all years (seasonal surge)
- **North region** leads in order volume; **West** has highest avg order value
- Orders with **10–20% discounts** show the best revenue-to-discount ratio
- **UPI** is the most preferred payment method (~30% of orders)

---

## 🗺️ Tableau Dashboard

The Python dashboard replicates the following Tableau KPIs:
- Monthly Revenue Line Chart
- Regional Revenue Bar Chart
- Category Revenue Breakdown
- Seasonal Heatmap (Year × Month)
- Payment Method Distribution

---

## 📬 Contact

**Aaryan Pranay** · [LinkedIn](https://www.linkedin.com/in/iamaaryan01) · [GitHub](https://github.com/Iamaaryan0)

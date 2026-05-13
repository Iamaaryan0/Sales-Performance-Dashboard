"""
Sales Performance Dashboard
Author: Aaryan Pranay
Description: Analysis of 50,000+ e-commerce sales records using Python & SQL,
             with visualizations replicating key Tableau KPIs.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.ticker as mticker
import seaborn as sns
import sqlite3
import os

# ── Style ────────────────────────────────────────────────────────────────────
plt.rcParams.update({
    'figure.facecolor': '#0f1117',
    'axes.facecolor':   '#1a1d27',
    'axes.edgecolor':   '#3a3d4d',
    'axes.labelcolor':  '#c8ccd8',
    'xtick.color':      '#c8ccd8',
    'ytick.color':      '#c8ccd8',
    'text.color':       '#e0e3ef',
    'grid.color':       '#2a2d3d',
    'grid.linestyle':   '--',
    'grid.alpha':       0.5,
    'font.family':      'DejaVu Sans',
})
ACCENT   = '#7c6ef7'
ACCENT2  = '#f7916e'
ACCENT3  = '#4ec9b0'
PALETTE  = [ACCENT, ACCENT2, ACCENT3, '#f7c96e', '#e06ef7', '#6eaef7', '#6ef7a0']


# ── Data Generation ──────────────────────────────────────────────────────────
def generate_data(n=50000):
    import random
    from datetime import datetime, timedelta
    random.seed(42); np.random.seed(42)

    regions    = ['North', 'South', 'East', 'West', 'Central']
    categories = ['Electronics', 'Clothing', 'Home & Kitchen', 'Sports', 'Books', 'Beauty', 'Toys']
    sub_cats   = {
        'Electronics':    ['Laptops', 'Phones', 'Tablets', 'Accessories'],
        'Clothing':       ['Men', 'Women', 'Kids', 'Footwear'],
        'Home & Kitchen': ['Cookware', 'Furniture', 'Decor', 'Appliances'],
        'Sports':         ['Fitness', 'Outdoor', 'Team Sports', 'Yoga'],
        'Books':          ['Fiction', 'Non-Fiction', 'Academic', 'Children'],
        'Beauty':         ['Skincare', 'Haircare', 'Makeup', 'Fragrance'],
        'Toys':           ['Action Figures', 'Board Games', 'Educational', 'Outdoor'],
    }
    base_prices = {
        'Electronics': (5000, 80000), 'Clothing': (500, 5000),
        'Home & Kitchen': (1000, 30000), 'Sports': (500, 15000),
        'Books': (200, 2000), 'Beauty': (300, 5000), 'Toys': (500, 8000),
    }
    start = datetime(2022, 1, 1); end = datetime(2024, 12, 31)
    days  = (end - start).days

    cats  = [random.choice(categories) for _ in range(n)]
    prices= [round(random.uniform(*base_prices[c]), 2) for c in cats]
    qty   = [random.randint(1, 5) for _ in range(n)]
    disc  = [round(random.uniform(0, 0.30), 2) for _ in range(n)]
    rev   = [round(p * q * (1 - d), 2) for p, q, d in zip(prices, qty, disc)]
    dates = sorted([start + timedelta(days=random.randint(0, days)) for _ in range(n)])

    return pd.DataFrame({
        'order_id':      [f'ORD{str(i).zfill(6)}' for i in range(1, n+1)],
        'date':          dates,
        'region':        [random.choice(regions) for _ in range(n)],
        'category':      cats,
        'sub_category':  [random.choice(sub_cats[c]) for c in cats],
        'customer_id':   [f'CUST{random.randint(10000,99999)}' for _ in range(n)],
        'customer_type': [random.choices(['New','Returning','Premium'], weights=[40,45,15])[0] for _ in range(n)],
        'unit_price':    prices,
        'quantity':      qty,
        'discount':      disc,
        'revenue':       rev,
        'payment_method':[random.choice(['Credit Card','Debit Card','UPI','Net Banking','COD']) for _ in range(n)],
        'order_status':  [random.choices(['Delivered','Returned','Cancelled'], weights=[85,10,5])[0] for _ in range(n)],
    })


# ── SQL Analysis ─────────────────────────────────────────────────────────────
def run_sql_analysis(df):
    conn = sqlite3.connect(':memory:')
    df.to_sql('sales', conn, index=False, if_exists='replace')

    queries = {
        "monthly_revenue": """
            SELECT strftime('%Y-%m', date) AS month,
                   ROUND(SUM(revenue), 2)   AS total_revenue,
                   COUNT(order_id)           AS order_count
            FROM sales
            WHERE order_status = 'Delivered'
            GROUP BY month ORDER BY month
        """,
        "top_categories": """
            SELECT category,
                   ROUND(SUM(revenue), 2) AS revenue,
                   COUNT(order_id)         AS orders
            FROM sales WHERE order_status='Delivered'
            GROUP BY category ORDER BY revenue DESC
        """,
        "regional_performance": """
            SELECT region,
                   ROUND(SUM(revenue), 2)   AS revenue,
                   COUNT(DISTINCT customer_id) AS unique_customers
            FROM sales WHERE order_status='Delivered'
            GROUP BY region ORDER BY revenue DESC
        """,
        "seasonal_trends": """
            SELECT strftime('%m', date) AS month_num,
                   ROUND(AVG(revenue), 2) AS avg_revenue
            FROM sales WHERE order_status='Delivered'
            GROUP BY month_num ORDER BY month_num
        """,
    }
    results = {k: pd.read_sql(v, conn) for k, v in queries.items()}
    conn.close()
    return results


# ── Dashboard ────────────────────────────────────────────────────────────────
def build_dashboard(df, sql):
    delivered = df[df['order_status'] == 'Delivered']

    # KPI values
    total_rev   = delivered['revenue'].sum()
    total_orders= len(delivered)
    avg_order   = delivered['revenue'].mean()
    unique_custs= delivered['customer_id'].nunique()

    fig = plt.figure(figsize=(22, 16), facecolor='#0f1117')
    fig.suptitle('Sales Performance Dashboard', fontsize=26, fontweight='bold',
                 color='white', y=0.98)

    gs = gridspec.GridSpec(4, 4, figure=fig, hspace=0.55, wspace=0.40,
                           top=0.93, bottom=0.05, left=0.05, right=0.97)

    # ── KPI cards ────────────────────────────────────────────────────────────
    kpis = [
        (f'₹{total_rev/1e7:.2f} Cr', 'Total Revenue', ACCENT),
        (f'{total_orders:,}',         'Total Orders',  ACCENT2),
        (f'₹{avg_order:,.0f}',        'Avg Order Value',ACCENT3),
        (f'{unique_custs:,}',         'Unique Customers','#f7c96e'),
    ]
    for i, (val, label, col) in enumerate(kpis):
        ax = fig.add_subplot(gs[0, i])
        ax.set_facecolor('#1a1d27')
        ax.set_xlim(0, 1); ax.set_ylim(0, 1)
        ax.axis('off')
        for spine in ax.spines.values():
            spine.set_edgecolor(col); spine.set_linewidth(2); spine.set_visible(True)
        ax.text(0.5, 0.62, val,  ha='center', va='center', fontsize=18,
                fontweight='bold', color=col)
        ax.text(0.5, 0.28, label, ha='center', va='center', fontsize=9,
                color='#a0a3b1')

    # ── Monthly Revenue ───────────────────────────────────────────────────────
    ax1 = fig.add_subplot(gs[1, :3])
    ax1.set_facecolor('#1a1d27')
    mr = sql['monthly_revenue'].copy()
    mr['month'] = pd.to_datetime(mr['month'])
    ax1.plot(mr['month'], mr['total_revenue']/1e5, color=ACCENT, linewidth=2.5, zorder=3)
    ax1.fill_between(mr['month'], mr['total_revenue']/1e5, alpha=0.18, color=ACCENT)
    ax1.set_title('Monthly Revenue (₹ Lakhs)', color='white', fontsize=12, pad=8)
    ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x:.0f}L'))
    ax1.grid(True); ax1.tick_params(axis='x', rotation=45)

    # ── Order Volume bar ─────────────────────────────────────────────────────
    ax2 = fig.add_subplot(gs[1, 3])
    ax2.set_facecolor('#1a1d27')
    rc = sql['regional_performance']
    bars = ax2.barh(rc['region'], rc['revenue']/1e5, color=PALETTE[:len(rc)], edgecolor='none')
    ax2.set_title('Revenue by Region (₹L)', color='white', fontsize=11, pad=8)
    ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:.0f}'))
    ax2.grid(True, axis='x')
    for bar in bars:
        ax2.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
                 f'₹{bar.get_width():.0f}L', va='center', fontsize=7, color='#a0a3b1')

    # ── Category Breakdown ────────────────────────────────────────────────────
    ax3 = fig.add_subplot(gs[2, :2])
    ax3.set_facecolor('#1a1d27')
    tc = sql['top_categories'].sort_values('revenue')
    bars3 = ax3.barh(tc['category'], tc['revenue']/1e5, color=PALETTE[:len(tc)], edgecolor='none')
    ax3.set_title('Revenue by Category (₹L)', color='white', fontsize=12, pad=8)
    ax3.grid(True, axis='x')

    # ── Seasonal heatmap ──────────────────────────────────────────────────────
    ax4 = fig.add_subplot(gs[2, 2:])
    ax4.set_facecolor('#1a1d27')
    delivered2 = delivered.copy()
    delivered2['month'] = pd.to_datetime(delivered2['date']).dt.month
    delivered2['year']  = pd.to_datetime(delivered2['date']).dt.year
    pivot = delivered2.groupby(['year','month'])['revenue'].sum().unstack(fill_value=0) / 1e5
    sns.heatmap(pivot, ax=ax4, cmap='viridis', linewidths=0.4,
                fmt='.0f', annot=True, annot_kws={'size':7},
                cbar_kws={'label':'Revenue (₹L)'})
    ax4.set_title('Seasonal Revenue Heatmap (₹L)', color='white', fontsize=12, pad=8)
    ax4.set_xlabel('Month'); ax4.set_ylabel('Year')
    month_labels = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    ax4.set_xticklabels(month_labels, rotation=45)

    # ── Customer Type Pie ─────────────────────────────────────────────────────
    ax5 = fig.add_subplot(gs[3, 0])
    ax5.set_facecolor('#1a1d27')
    ct = delivered['customer_type'].value_counts()
    ax5.pie(ct, labels=ct.index, colors=PALETTE[:len(ct)], autopct='%1.1f%%',
            startangle=90, textprops={'color':'white','fontsize':9})
    ax5.set_title('Customer Type Mix', color='white', fontsize=11, pad=8)

    # ── Payment Method ────────────────────────────────────────────────────────
    ax6 = fig.add_subplot(gs[3, 1])
    ax6.set_facecolor('#1a1d27')
    pm = delivered['payment_method'].value_counts()
    ax6.barh(pm.index, pm.values, color=PALETTE[:len(pm)], edgecolor='none')
    ax6.set_title('Payment Methods', color='white', fontsize=11, pad=8)
    ax6.grid(True, axis='x')

    # ── Discount vs Revenue scatter ───────────────────────────────────────────
    ax7 = fig.add_subplot(gs[3, 2:])
    ax7.set_facecolor('#1a1d27')
    sample = delivered.sample(2000, random_state=42)
    scatter_colors = [PALETTE[['Electronics','Clothing','Home & Kitchen',
                                'Sports','Books','Beauty','Toys'].index(c) % len(PALETTE)]
                      for c in sample['category']]
    ax7.scatter(sample['discount']*100, sample['revenue']/1000,
                c=scatter_colors, alpha=0.45, s=12, edgecolors='none')
    ax7.set_xlabel('Discount %'); ax7.set_ylabel('Revenue (₹K)')
    ax7.set_title('Discount vs Revenue by Category', color='white', fontsize=11, pad=8)
    ax7.grid(True)
    # Legend
    from matplotlib.patches import Patch
    cats = ['Electronics','Clothing','Home & Kitchen','Sports','Books','Beauty','Toys']
    legend_elements = [Patch(facecolor=PALETTE[i % len(PALETTE)], label=c) for i, c in enumerate(cats)]
    ax7.legend(handles=legend_elements, fontsize=7, loc='upper right',
               facecolor='#1a1d27', edgecolor='#3a3d4d', labelcolor='white')

    os.makedirs('output', exist_ok=True)
    plt.savefig('output/sales_dashboard.png', dpi=150, bbox_inches='tight',
                facecolor='#0f1117')
    print("✅  Dashboard saved → output/sales_dashboard.png")
    plt.show()


# ── Entry Point ───────────────────────────────────────────────────────────────
if __name__ == '__main__':
    print("Generating 50,000-row sales dataset …")
    df  = generate_data()
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/sales_data.csv', index=False)
    print(f"  Saved {len(df):,} rows → data/sales_data.csv")

    print("Running SQL analysis …")
    sql = run_sql_analysis(df)

    print("Building dashboard …")
    build_dashboard(df, sql)

    # Print summary
    delivered = df[df['order_status'] == 'Delivered']
    print(f"\n{'='*50}")
    print("KEY METRICS SUMMARY")
    print(f"{'='*50}")
    print(f"Total Revenue   : ₹{delivered['revenue'].sum()/1e7:.2f} Crore")
    print(f"Total Orders    : {len(delivered):,}")
    print(f"Avg Order Value : ₹{delivered['revenue'].mean():,.2f}")
    print(f"Unique Customers: {delivered['customer_id'].nunique():,}")
    print(f"Top Category    : {sql['top_categories'].iloc[0]['category']}")
    print(f"Top Region      : {sql['regional_performance'].iloc[0]['region']}")

"""
generate_data.py
Generates a synthetic sales dataset (data/sales_data.csv) and a synthetic
customer reviews dataset (data/customer_reviews.csv) used by the dashboard.

Run once:  python generate_data.py
"""

import numpy as np
import pandas as pd

np.random.seed(42)

# ---------------------------------------------------------------
# 1. Sales data
# ---------------------------------------------------------------
regions = ["North", "South", "East", "West", "Central"]
categories = {
    "Electronics": ["Laptop", "Smartphone", "Headphones", "Tablet", "Smartwatch"],
    "Furniture": ["Office Chair", "Study Desk", "Bookshelf", "Sofa", "Bed Frame"],
    "Clothing": ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Cap"],
    "Groceries": ["Rice Bag", "Cooking Oil", "Snack Pack", "Beverages", "Spices"],
    "Sports": ["Cricket Bat", "Football", "Yoga Mat", "Dumbbells", "Tennis Racket"],
}

n_rows = 3000
dates = pd.date_range(start="2024-01-01", end="2025-12-31", freq="D")

rows = []
order_id = 1000

for _ in range(n_rows):
    date = np.random.choice(dates)
    region = np.random.choice(regions)
    category = np.random.choice(list(categories.keys()))
    product = np.random.choice(categories[category])
    quantity = np.random.randint(1, 15)
    unit_price = round(np.random.uniform(10, 500), 2)
    revenue = round(quantity * unit_price, 2)
    cost = round(revenue * np.random.uniform(0.5, 0.8), 2)
    profit = round(revenue - cost, 2)
    customer = f"CUST{np.random.randint(1000, 1200)}"

    rows.append(
        {
            "Order_ID": order_id,
            "Date": pd.to_datetime(date),
            "Region": region,
            "Category": category,
            "Product": product,
            "Quantity": quantity,
            "Unit_Price": unit_price,
            "Revenue": revenue,
            "Cost": cost,
            "Profit": profit,
            "Customer_ID": customer,
        }
    )
    order_id += 1

df = pd.DataFrame(rows).sort_values("Date").reset_index(drop=True)
df.to_csv("data/sales_data.csv", index=False)
print(f"Saved data/sales_data.csv with {len(df)} rows")

# ---------------------------------------------------------------
# 2. Customer reviews data (used for TextBlob sentiment analysis)
# ---------------------------------------------------------------
sample_reviews = [
    "Absolutely love this product, works perfectly!",
    "Terrible quality, broke after two days.",
    "Great value for money, would buy again.",
    "Not what I expected, quite disappointed.",
    "Excellent service and fast delivery.",
    "The product is okay, nothing special.",
    "Worst purchase ever, complete waste of money.",
    "Superb design and very durable.",
    "Average product, does the job.",
    "I am extremely happy with this purchase!",
    "Poor packaging, item arrived damaged.",
    "Highly recommend this to everyone.",
    "It stopped working within a week, very bad.",
    "Fantastic experience, five stars!",
    "Decent product but overpriced.",
]

review_rows = []
for i in range(300):
    review_rows.append(
        {
            "Review_ID": i + 1,
            "Customer_ID": f"CUST{np.random.randint(1000, 1200)}",
            "Product": np.random.choice(
                [p for plist in categories.values() for p in plist]
            ),
            "Review_Text": np.random.choice(sample_reviews),
        }
    )

reviews_df = pd.DataFrame(review_rows)
reviews_df.to_csv("data/customer_reviews.csv", index=False)
print(f"Saved data/customer_reviews.csv with {len(reviews_df)} rows")

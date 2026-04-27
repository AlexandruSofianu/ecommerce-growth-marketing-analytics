
import pandas as pd

# Load datasets
customers = pd.read_csv("../data/customers.csv")
products = pd.read_csv("../data/products.csv")
transactions = pd.read_csv("../data/transactions.csv")
campaigns = pd.read_csv("../data/campaigns.csv")
events = pd.read_csv("../data/events.csv")

# -------------------------
# Standardize column names
# -------------------------
datasets = [customers, products, transactions, campaigns, events]

for df in datasets:
    df.columns = (
        df.columns
        .str.lower()
        .str.strip()
        .str.replace(" ", "_")
    )

# -------------------------
# Convert date columns
# -------------------------
customers["signup_date"] = pd.to_datetime(customers["signup_date"])
products["launch_date"] = pd.to_datetime(products["launch_date"])
transactions["timestamp"] = pd.to_datetime(transactions["timestamp"])
campaigns["start_date"] = pd.to_datetime(campaigns["start_date"])
campaigns["end_date"] = pd.to_datetime(campaigns["end_date"])
events["timestamp"] = pd.to_datetime(events["timestamp"])

# -------------------------
# Clean transactions
# -------------------------
transactions["product_id"] = transactions["product_id"].astype("Int64")
transactions["gross_revenue"] = transactions["gross_revenue"].fillna(0)

transactions["transaction_date"] = transactions["timestamp"].dt.date
transactions["transaction_year"] = transactions["timestamp"].dt.year
transactions["transaction_month"] = transactions["timestamp"].dt.month
transactions["transaction_year_month"] = transactions["timestamp"].dt.to_period("M").astype(str)

transactions["net_revenue"] = transactions["gross_revenue"] * (1 - transactions["discount_applied"])
transactions["net_revenue"] = transactions["net_revenue"].round(2)

transactions["is_refunded"] = transactions["refund_flag"].apply(lambda x: "Yes" if x == 1 else "No")

# -------------------------
# Clean events
# -------------------------
events["product_id"] = events["product_id"].astype("Int64")
events["device_type"] = events["device_type"].fillna("Unknown")

events["event_date"] = events["timestamp"].dt.date
events["event_year"] = events["timestamp"].dt.year
events["event_month"] = events["timestamp"].dt.month
events["event_year_month"] = events["timestamp"].dt.to_period("M").astype(str)

# -------------------------
# Clean campaigns
# -------------------------
campaigns["campaign_duration_days"] = (campaigns["end_date"] - campaigns["start_date"]).dt.days

# -------------------------
# Save cleaned files
# -------------------------
customers.to_csv("../data/cleaned_customers.csv", index=False)
products.to_csv("../data/cleaned_products.csv", index=False)
transactions.to_csv("../data/cleaned_transactions.csv", index=False)
campaigns.to_csv("../data/cleaned_campaigns.csv", index=False)
events.to_csv("../data/cleaned_events.csv", index=False)

print("All cleaned datasets created successfully!")
print("Customers:", customers.shape)
print("Products:", products.shape)
print("Transactions:", transactions.shape)
print("Campaigns:", campaigns.shape)
print("Events:", events.shape)
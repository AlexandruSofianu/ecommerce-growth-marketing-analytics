import pandas as pd

print("START BUILDING MASTER TABLE")

# Load cleaned datasets
customers = pd.read_csv("../data/cleaned_customers.csv")
products = pd.read_csv("../data/cleaned_products.csv")
transactions = pd.read_csv("../data/cleaned_transactions.csv")
campaigns = pd.read_csv("../data/cleaned_campaigns.csv")

# Merge transactions with customers
master = transactions.merge(
    customers,
    on="customer_id",
    how="left"
)

# Merge with products
master = master.merge(
    products,
    on="product_id",
    how="left"
)

# Merge with campaigns
master = master.merge(
    campaigns,
    on="campaign_id",
    how="left"
)

# Create business fields
master["order_value"] = master["net_revenue"]
master["is_campaign_order"] = master["campaign_id"].apply(lambda x: "No" if x == 0 else "Yes")

master["customer_age_group"] = pd.cut(
    master["age"],
    bins=[0, 24, 34, 44, 54, 100],
    labels=["18-24", "25-34", "35-44", "45-54", "55+"]
)

master["refund_status"] = master["refund_flag"].apply(lambda x: "Refunded" if x == 1 else "Completed")

# Save master table
master.to_csv("../data/master_ecommerce.csv", index=False)

print("MASTER TABLE CREATED SUCCESSFULLY")
print("Rows and columns:", master.shape)
print(master.head())
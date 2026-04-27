import pandas as pd

files = [
    "customers.csv",
    "products.csv",
    "transactions.csv",
    "campaigns.csv",
    "events.csv"
]

for file in files:
    print("\n" + "=" * 60)
    print(f"Checking file: {file}")
    print("=" * 60)

    # Read only first 10,000 rows for quick inspection
    df = pd.read_csv(f"../data/{file}", nrows=10000)

    print("Preview rows and columns:", df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nMissing values in preview:")
    print(df.isnull().sum())

    print("\nData types:")
    print(df.dtypes)
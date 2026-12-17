import os
import pandas as pd

if not os.path.exists("sales_data.csv"):
    sales = {
        "Txn_ID": ["T101", "T102", "T103", "T104", "T105", "T106", "T107", "T108"],
        "Customer": ["Aman", "Riya", "Karan", "Neha", "Vikram", "Simran", "Kabir", "Ananya"],
        "City": ["Delhi", "Pune", "Delhi", "Chandigarh", "Pune", "Delhi", "Chandigarh", "Pune"],
        "Category": ["Electronics", "Stationery", "Furniture", "Electronics",
                     "Electronics", "Stationery", "Furniture", "Stationery"],
        "Amount": [3200, 450, 4500, 1800, 2600, 750, 3900, 1200]
    }
    pd.DataFrame(sales).to_csv("sales_data.csv", index=False)

df = pd.read_csv("sales_data.csv")

line = "=" * 49

print(line)
print("              SALES DATA ANALYSIS")
print(line)

print("\n--- 1. All Sales Transactions ---")
print(df.to_string(index=False))

print(f"\nDataset Shape: {df.shape}")
print("First 5 Rows :")
print(df.head().to_string(index=False))

min_amt = float(input("\nEnter minimum amount to filter: "))
result = df[df["Amount"] >= min_amt]

print(f"\n--- 2. Transactions with Amount >= {min_amt:.2f} ---")
if result.empty:
    print("No records found.")
else:
    print(result.to_string(index=False))
print(f"Total Matching Records: {len(result)}")

city = input("\nEnter City name to filter: ").strip()
city_result = df[(df["City"] == city) & (df["Amount"] >= min_amt)]

print(f"\n--- 3. Transactions in '{city}' with Amount >= {min_amt:.2f} ---")
if city_result.empty:
    print("No records found.")
else:
    print(city_result.to_string(index=False))
print(f"Total Matching Records: {len(city_result)}")

print(line)

import pandas as pd

df = pd.read_csv('CustomerInteractions.csv')

# Count the total revenue of all regions
revenue_sum = df['Revenue'].sum()

# Summing the revenue column for every unique region
region_revenue = df.groupby('Region')['Revenue'].sum()


# Count the transactions per region
region_transaction_count = df.groupby('Region').size()

# Revenue
print("--- REVENUE PER REGION ---")
print(region_revenue.map('${:,.2f}'.format).to_frame(name='Total Revenue'))

# Grand Total
print(f"\nTOTAL REVENUE: ${revenue_sum:,.2f}\n")

# Transactions
print("--- TRANSACTIONS PER REGION ---")
print(region_transaction_count.to_frame(name='Count'))
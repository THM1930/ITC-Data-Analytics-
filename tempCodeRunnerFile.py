import pandas as pd

df = pd.read_csv('CustomerInteractions.csv')

# Count the total revenue of all regions
revenue_sum = df['Revenue'].sum()

# Summing the revenue column for every unique region
region_revenue = df.groupby('Region')['Revenue'].sum().rename("Total Revenue")

# Count the transactions per region
region_transaction_count = df.groupby('Region').size().rename("Transactions")

print('--- Revenue per region ---')
print(region_revenue)

print(f'\nTotal Revenue: ${revenue_sum:,.2f}')

print('\n--- Transactions per region ---')
print(region_transaction_count)




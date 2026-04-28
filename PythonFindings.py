import pandas as pd

# Load
data = pd.read_csv("Sql Findings  - LeftJoinCustomerInteractionandProfiles.csv")

# REVENUE PER REGION (Sorted Most to Least)
region_revenue = data.groupby('Region')['Revenue'].sum().sort_values(ascending=False)

# TRANSACTIONS PER REGION (Sorted Most to Least)
region_counts = data.groupby('Region').size().sort_values(ascending=False)

# AVERAGE LIFETIME VALUE PER PRODUCT SERVICE (Sorted Most to Least)
product_ltv = data.groupby('Product_Service')['Lifetime_Value'].mean().sort_values(ascending=False)

# TRANSACTIONS PER BUSINESS LINE PER PARTY TYPE (Sorted by Total Volume). Extract the party type (1st vs 3rd)
data['Party_Type'] = data['Data_Source'].str.split(' - ').str[0]

# Calculate total count per business line to determine sorting order
business_totals = data.groupby('Business_Line').size().sort_values(ascending=False)
# Group by both and unstack, then reorder based on total volume
party_engagement = data.groupby(['Business_Line', 'Party_Type']).size().unstack(fill_value=0)
party_engagement_sorted = party_engagement.loc[business_totals.index]

# Display the sorted reports
print("\n--- REVENUE PER REGION (Sorted) ---")
print(region_revenue.map('${:,.2f}'.format).to_frame(name='Total Revenue'))

print("\n--- TRANSACTIONS PER REGION (Sorted) ---")
print(region_counts.to_frame(name='Count'))

print("\n--- AVERAGE LIFETIME VALUE PER PRODUCT SERVICE (Sorted) ---")
print(product_ltv.map('${:,.2f}'.format).to_frame(name='Avg Customer LTV'))

print("\n--- TRANSACTIONS PER BUSINESS LINE BY PARTY TYPE (Sorted by Total Volume) ---")
print(party_engagement_sorted)
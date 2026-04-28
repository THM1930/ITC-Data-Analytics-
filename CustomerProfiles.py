import pandas as pd

df = pd.read_csv("CustomerProfiles.csv")

# Categorize customers (1 line = Single, more than 1 = Multi)
df['Type'] = 'Multi-Channel'
df.loc[df['Business Lines Engaged'] == 1, 'Type'] = 'Single-Channel'

# Calculate the average Lifetime Value
channel_ltv = df.groupby('Type')['Lifetime Value'].mean()

# .to_frame() makes it a table, .map adds the $ and commas
print(channel_ltv.map('${:,.2f}'.format).to_frame(name='Avg Lifetime Value'))

# Extra space
print("\n" * 2)
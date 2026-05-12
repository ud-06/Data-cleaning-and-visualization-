import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. LOAD DATA
file_path = '/content/priceoye_laptops_version_2.csv' # Using the newly provided file path
df = pd.read_csv(file_path)

# 2. DATA CLEANING
# Remove index column if it exists
if 'Unnamed: 0' in df.columns:
    df.drop(columns=['Unnamed: 0'], inplace=True)

# Handle Missing Prices: If 'Actual Price' is empty, use 'Discounted Price'
df['Actual Price'] = df['Actual Price'].fillna(df['Discounted Price'])

# Handle Missing Savings: Fill with '0% OFF' and convert to numeric
df['Saving'] = df['Saving'].fillna('0% OFF')
df['Saving_Pct'] = df['Saving'].str.extract(r'(\d+)').astype(float).fillna(0) # Changed to raw string to avoid SyntaxWarning

# Fill missing Ratings/Reviews with 0
df['Rating'] = df['Rating'].fillna(0)
df['Reviews'] = df['Reviews'].fillna(0)

# Fill categorical gaps
df['Core'] = df['Core'].fillna('Unknown')
df['SSD'] = df['SSD'].fillna('Unknown')

# 3. HANDLING OUTLIERS (for visualization)
# Capping extreme prices using the IQR method to keep charts readable
Q1 = df['Discounted Price'].quantile(0.25)
Q3 = df['Discounted Price'].quantile(0.75)
IQR = Q3 - Q1
upper_limit = Q3 + 1.5 * IQR
df['Price_Capped'] = np.where(df['Discounted Price'] > upper_limit, upper_limit, df['Discounted Price'])

# 4. VISUALIZATION DASHBOARD
plt.style.use('ggplot')
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Chart 1: Brand Counts
sns.countplot(ax=axes[0, 0], data=df, x='Brand', order=df['Brand'].value_counts().index, palette='viridis', hue='Brand', legend=False)
axes[0, 0].set_title('Market Share: Number of Laptops by Brand')
axes[0, 0].tick_params(axis='x', rotation=45)

# Chart 2: Avg Price by Brand
avg_price = df.groupby('Brand')['Discounted Price'].mean().sort_values(ascending=False).reset_index()
sns.barplot(ax=axes[0, 1], data=avg_price, x='Brand', y='Discounted Price', palette='magma', hue='Brand', legend=False)
axes[0, 1].set_title('Average Selling Price by Brand')
axes[0, 1].tick_params(axis='x', rotation=45)

# Chart 3: Savings Distribution
sns.histplot(ax=axes[1, 0], data=df[df['Saving_Pct'] > 0], x='Saving_Pct', bins=15, kde=True, color='teal')
axes[1, 0].set_title('Distribution of Discount Percentages')

# Chart 4: Price vs Discount Relationship
sns.scatterplot(ax=axes[1, 1], data=df, x='Actual Price', y='Discounted Price', hue='Brand', alpha=0.6)
axes[1, 1].set_title('Price Comparison: Actual vs Discounted')

plt.tight_layout()
plt.savefig('laptop_analysis_dashboard.png')
plt.show()

# 5. EXPORT RESULTS
df.to_csv('cleaned_laptop_data.csv', index=False)
print("Project Complete! Cleaned file and Dashboard image are ready.")
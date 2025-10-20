import pandas as pd

# Load the cleaned data from the 'data' folder
df = pd.read_csv('data/Amazon_Sale_Report_Cleaned.csv')

# Convert 'Date' column back to datetime for robust indexing
df['Date'] = pd.to_datetime(df['Date'])

# --- 1. Monthly and Yearly Sales Performance ---

# To get correct MoM growth, we need to ensure months are in order.
# We'll use the 'Date' to create a Year-Month key for sorting.
df['YearMonth'] = df['Date'].dt.to_period('M')

# Group by YearMonth and calculate total Amount and Quantity
monthly_sales = df.groupby('YearMonth').agg(
    Total_Sales_Amount=('Amount', 'sum'),
    Total_Quantity_Sold=('Qty', 'sum')
).reset_index()

# Sort by YearMonth
monthly_sales = monthly_sales.sort_values(by='YearMonth')

# Calculate Month-over-Month Sales Growth (%)
# MoM Growth = (Current Month Sales - Previous Month Sales) / Previous Month Sales * 100
monthly_sales['MoM_Sales_Growth'] = monthly_sales['Total_Sales_Amount'].pct_change() * 100
monthly_sales['MoM_Sales_Growth'] = monthly_sales['MoM_Sales_Growth'].round(2)

print("\n--- 3.1.1 Monthly Sales and MoM Growth ---")
# Display the results, converting YearMonth back to string for clean output
monthly_sales['YearMonth'] = monthly_sales['YearMonth'].astype(str)
print(monthly_sales.to_string(index=False))


# --- 2. Day of Week Performance ---

# Group by DayOfWeek and calculate performance
day_sales = df.groupby('DayOfWeek').agg(
    Total_Sales_Amount=('Amount', 'sum'),
    Average_Order_Value=('Amount', 'mean'),
    Total_Quantity_Sold=('Qty', 'sum')
).reset_index()

# Define the order of the days for proper sorting (since 'DayOfWeek' is a string)
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
day_sales['DayOfWeek'] = pd.Categorical(day_sales['DayOfWeek'], categories=day_order, ordered=True)
day_sales = day_sales.sort_values('DayOfWeek')

print("\n--- 3.1.2 Sales Performance by Day of Week ---")
print(day_sales.to_string(index=False, float_format='%.2f'))

# --- 3. Channel Performance (Review) ---

# Group by Fulfillment channel and calculate performance (Sales and Quantity)
fulfillment_summary = df.groupby('Fulfilment').agg(
    Total_Orders=('Order ID', 'nunique'),
    Total_Sales_Amount=('Amount', 'sum'),
    Total_Quantity_Sold=('Qty', 'sum'),
    Average_Order_Value=('Amount', 'mean')
).reset_index()

print("\n--- 3.1.3 Fulfillment Channel Performance Summary ---")
print(fulfillment_summary.to_string(index=False, float_format='%.2f'))  

# --- Objective 2: Product Analysis (Size Distribution) ---

# Group by Size and calculate total quantity sold, sales amount, and order count
size_analysis = df.groupby('Size').agg(
    Total_Sales_Amount=('Amount', 'sum'),
    Total_Quantity_Sold=('Qty', 'sum'),
    Total_Orders=('Order ID', 'nunique'),
    Average_Qty_Per_Order=('Qty', 'mean')
).reset_index()

# Sort by Total Quantity Sold to identify the most popular sizes
size_analysis = size_analysis.sort_values(by='Total_Quantity_Sold', ascending=False)

# Format the output for readability
size_analysis['Average_Qty_Per_Order'] = size_analysis['Average_Qty_Per_Order'].round(2)
size_analysis['Total_Sales_Amount'] = size_analysis['Total_Sales_Amount'].map('{:,.2f}'.format)
size_analysis['Total_Orders'] = size_analysis['Total_Orders'].map('{:,.0f}'.format)
size_analysis['Total_Quantity_Sold'] = size_analysis['Total_Quantity_Sold'].map('{:,.0f}'.format)


print("\n--- Objective 2: Product Analysis by Size ---")
print(size_analysis.to_string(index=False))

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned data from the 'data' folder
df = pd.read_csv('data/Amazon_Sale_Report_Cleaned.csv')

# --- Objective 5: Geographical Analysis (Top 10 States) ---

# Group by ship-state and calculate total sales
state_sales = df.groupby('ship-state')['Amount'].sum().sort_values(ascending=False).reset_index().head(10)

print("\n--- Objective 5: Top 10 Selling States by Total Sales Amount ---")
# Format the Amount column for clear printing
state_sales['Amount'] = state_sales['Amount'].map('{:,.2f}'.format)
print(state_sales.to_string(index=False))


# --- Objective 3 & 5: Fulfillment Analysis by Location ---

# Get the list of the Top 5 Selling States
top_5_states = df.groupby('ship-state')['Amount'].sum().nlargest(5).index.tolist()

# Filter the DataFrame to only include transactions in the Top 5 States
df_top_states = df[df['ship-state'].isin(top_5_states)]

# Cross-tabulate Fulfilment, State, and key metrics
fulfillment_geo_analysis = df_top_states.groupby(['ship-state', 'Fulfilment']).agg(
    Total_Orders=('Order ID', 'nunique'),
    Avg_Order_Value=('Amount', 'mean'),
    Avg_Qty_Per_Order=('Qty', 'mean')
).reset_index()

# Format the output
fulfillment_geo_analysis['Avg_Order_Value'] = fulfillment_geo_analysis['Avg_Order_Value'].round(2)
fulfillment_geo_analysis['Avg_Qty_Per_Order'] = fulfillment_geo_analysis['Avg_Qty_Per_Order'].round(2)
fulfillment_geo_analysis['Total_Orders'] = fulfillment_geo_analysis['Total_Orders'].map('{:,.0f}'.format)


print("\n--- Objective 3 & 5: Fulfillment Comparison in Top 5 States ---")
print(fulfillment_geo_analysis.to_string(index=False))

# --- Visualization for Objective 5 ---
# For the final report, visualize the top 10 states

# Load the data again (for fresh calculation before formatting)
state_sales_plot = df.groupby('ship-state')['Amount'].sum().sort_values(ascending=False).reset_index().head(10)

plt.figure(figsize=(10, 7))
sns.barplot(x='Amount', y='ship-state', data=state_sales_plot, palette='magma')
plt.title('Top 10 Selling States by Total Sales Amount')
plt.xlabel('Total Sales Amount (in Millions INR)')
plt.ylabel('State')
# Convert the x-axis labels to Millions for cleaner display
plt.gca().get_xaxis().set_major_formatter(plt.FuncFormatter(lambda x, p: format(int(x/1000000), ',')))
plt.savefig('images/top_10_states_sales.png')
plt.close()

print("\n--- Visualization for Top 10 States Saved ---")
print("Bar plot for 'top_10_states_sales.png' saved in the 'images/' folder.")

# --- Objective 4: Customer Segmentation Analysis ---

# 1. B2B vs B2C Sales Performance
b2b_analysis = df.groupby('B2B').agg(
    Total_Sales_Amount=('Amount', 'sum'),
    Total_Orders=('Order ID', 'nunique'),
    Average_Order_Value=('Amount', 'mean')
).reset_index()

print("\n--- Objective 4.1: B2B vs B2C Sales Analysis ---")
b2b_analysis['Total_Sales_Amount'] = b2b_analysis['Total_Sales_Amount'].map('{:,.2f}'.format)
b2b_analysis['Total_Orders'] = b2b_analysis['Total_Orders'].map('{:,.0f}'.format)
b2b_analysis['Average_Order_Value'] = b2b_analysis['Average_Order_Value'].round(2)
print(b2b_analysis.to_string(index=False))


# 2. Sales and Quantity Breakdown by Order Status (Identifying Lost Sales)
status_analysis = df.groupby('Status').agg(
    Total_Orders=('Order ID', 'nunique'),
    Total_Sales_Amount=('Amount', 'sum'),
    Total_Quantity_Sold=('Qty', 'sum')
).reset_index()

# Calculate the share of each status relative to total orders
total_orders_sum = status_analysis['Total_Orders'].sum()
status_analysis['Order_Share'] = (status_analysis['Total_Orders'] / total_orders_sum * 100).round(2)

status_analysis = status_analysis.sort_values(by='Total_Sales_Amount', ascending=False)

print("\n--- Objective 4.2: Order Status and Lost Sales Analysis ---")
status_analysis['Total_Sales_Amount'] = status_analysis['Total_Sales_Amount'].map('{:,.2f}'.format)
status_analysis['Total_Orders'] = status_analysis['Total_Orders'].map('{:,.0f}'.format)
print(status_analysis.to_string(index=False))

print("\n--- All Detailed Analysis Completed. Ready for Final Report (Objective 6) ---")
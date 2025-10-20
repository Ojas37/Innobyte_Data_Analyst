import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set a consistent style for plots
sns.set_style("whitegrid")

# Load the cleaned data from the 'data' folder
df = pd.read_csv('data/Amazon_Sale_Report_Cleaned.csv')

# --- 3.1 Summary Statistics ---
print("\n--- 3.1 Descriptive Statistics for Amount and Quantity ---")

# Select numerical columns of interest
numerical_cols = ['Amount', 'Qty']

# Calculate and print summary statistics
print(df[numerical_cols].describe().T) 
# The .T (transpose) makes the output easier to read

# --- 3.2 Distribution Checks (Histograms and Box Plots) ---

# Function to create and save the plots
def plot_distributions(data, column):
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # Histogram
    sns.histplot(data[column], kde=True, ax=axes[0])
    axes[0].set_title(f'Distribution of {column} (Histogram)')
    
    # Box Plot
    sns.boxplot(x=data[column], ax=axes[1])
    axes[1].set_title(f'Distribution of {column} (Box Plot - Outliers)')
    
    # Save the plot
    plt.tight_layout()
    # Create an 'images' directory if it doesn't exist
    import os
    if not os.path.exists('images'):
        os.makedirs('images')
    plt.savefig(f'images/distribution_{column}.png')
    plt.close() # Close the figure to free memory

# Apply the function to the key numerical columns
plot_distributions(df, 'Amount')
plot_distributions(df, 'Qty')

print("\n--- 3.2 Distribution Plots Saved ---")
print("Histograms and Box Plots for 'Amount' and 'Qty' saved in the 'images/' folder.")

# --- 3.3 Frequency Counts (Categorical Columns) ---

categorical_cols = ['Fulfilment', 'Category', 'Sales Channel', 'ship-service-level']

print("\n--- 3.3 Frequency Counts and Unique Values ---")

for col in categorical_cols:
    # Get the value counts
    counts = df[col].value_counts()
    
    print(f"\n--- {col} Analysis ---")
    
    # Check if the column has a manageable number of unique values
    if df[col].nunique() < 20:
        print("All Value Counts:")
        print(counts.to_string())
    else:
        # For columns with many unique values (like Category), show the top 10
        print("Top 10 Value Counts:")
        print(counts.head(10).to_string())

# --- 2.2 Initial Visualizations ---

# Make sure you have loaded the necessary libraries and the DataFrame 'df'

# 1. Sales Over Time (Objective 1)
# Aggregate daily total sales and plot as a line graph
daily_sales = df.groupby('Date')['Amount'].sum().reset_index()

plt.figure(figsize=(14, 6))
sns.lineplot(x='Date', y='Amount', data=daily_sales)
plt.title('Daily Total Sales Over Time')
plt.xlabel('Date')
plt.ylabel('Total Sales Amount (INR)')
plt.savefig('images/daily_sales_trend.png')
plt.close()


# 2. Top Categories by Sales Amount
# Aggregate total sales by Category and select the top 10
category_sales = df.groupby('Category')['Amount'].sum().sort_values(ascending=False).head(10).reset_index()

plt.figure(figsize=(10, 6))
sns.barplot(x='Amount', y='Category', data=category_sales, palette='viridis')
plt.title('Top 10 Product Categories by Total Sales Amount')
plt.xlabel('Total Sales Amount (INR)')
plt.ylabel('Product Category')
plt.savefig('images/top_categories_sales.png')
plt.close()


# 3. Fulfillment Method vs. Total Sales (Objective 3)
fulfillment_sales = df.groupby('Fulfilment')['Amount'].sum().reset_index()

plt.figure(figsize=(8, 5))
sns.barplot(x='Fulfilment', y='Amount', data=fulfillment_sales, palette='pastel')
plt.title('Total Sales by Fulfillment Method')
plt.xlabel('Fulfillment Method')
plt.ylabel('Total Sales Amount (INR)')
plt.savefig('images/sales_by_fulfillment.png')
plt.close()


print("\n--- 2.2 Initial Visualizations Saved ---")
print("Line plot and bar plots saved in the 'images/' folder.")
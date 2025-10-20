# Data Analysis Project: Amazon Sales Report

## Project ID: 78G0OL

[cite_start]This project involves a comprehensive analysis of an Amazon sales transaction dataset to extract actionable insights and recommendations for optimizing sales strategies, inventory management, and overall business performance, as part of the Data Analyst internship task at InnoByte Services[cite: 10].

---

## 🚀 Objectives

The analysis successfully addressed all key business objectives:

1.  **Sales Overview:** Analyzed monthly trends, MoM growth, and daily sales patterns.
2.  **Product Analysis:** Identified dominant product categories, core inventory sizes (M, L, XL), and low-volume items.
3.  **Fulfillment Analysis:** Compared the performance of Amazon vs. Merchant fulfillment channels across key states.
4.  **Customer Segmentation:** Segmented sales by B2B/B2C status and quantified lost sales due to cancellation status (8.81% cancellation rate).
5.  **Geographical Analysis:** Identified core revenue-driving states, with Maharashtra and Karnataka leading sales.
6.  **Business Insights:** Provided a set of actionable recommendations to stabilize sales and reduce operational losses.

---

## 🛠️ Setup and Execution

### 1. Environment Setup

All dependencies are listed in `requirements.txt`. A virtual environment is required.

1.  **Activate the environment:**
    ```bash
    .venv\Scripts\activate
    ```

2.  **Install required libraries (pandas, numpy, matplotlib, seaborn):**
    ```bash
    pip install -r requirements.txt
    ```

### 2. Run Analysis Scripts

Ensure the original CSV file is in the `data/` directory.

1.  **Step 1: Data Cleaning**
    (This script generates the `Amazon_Sale_Report_Cleaned.csv` file.)
    ```bash
    python scripts/cleaning.py
    ```

2.  **Step 2: Detailed Analysis**
    (This script prints all analysis tables to the console and saves visualizations to the `images/` folder.)
    ```bash
    python scripts/sales_analysis.py
    ```

---

## 🔍 Key Findings

* **Operational Risk:** A high **8.81% order cancellation rate** was identified as the primary source of operational loss, indicating potential issues in merchant inventory or order processing.
* **AOV Opportunity:** B2B orders exhibit a significantly higher Average Order Value (AOV) of **₹700.81** compared to B2C orders, suggesting a viable niche for growth.
* **Geographical Focus:** The vast majority of sales are concentrated in **Maharashtra** and **Karnataka**.
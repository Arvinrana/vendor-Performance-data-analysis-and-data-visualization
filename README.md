# vendor-Performance-data-analysis-and-data-visualization
Vendor Performance & Pricing Optimization
Project Overview
This project focuses on evaluating vendor efficiency and profitability using a data-driven approach. By integrating SQL databases with Python’s analytical libraries, I conducted a deep dive into procurement metrics, vendor pricing strategies, and statistical validation of performance tiers to optimize supply chain decision-making.

Tech Stack
Database Management: MySQL (utilizing SQLAlchemy & PyMySQL)

Data Analysis: Python (Pandas, NumPy)

Statistical Testing: Scipy (Hypothesis testing via ttest_ind)

Data Visualization: Seaborn, Matplotlib

Environment: Jupyter Notebook

Key Tasks Performed
1. Data Pipeline & Integration
Built a robust connection between MySQL and Python to fetch live vendor data.

Queried and analyzed the vendor_sales_summary table to extract multi-dimensional performance metrics.

2. Exploratory Data Analysis (EDA)
Pricing Analysis: Calculated differences between purchase prices and sales prices to evaluate markup strategies.

Profitability Metrics: Derived Gross_Profit, Profit_Margin, and Sales_Purchase_Ratio to rank vendor value.

Efficiency Tracking: Analyzed Stock_Turnover and FreightCost impact on the bottom line.

Correlation Mapping: Used Seaborn heatmaps to identify relationships between order volume, freight costs, and total sales.

3. Statistical Hypothesis Testing
Objective: To determine if "Top-Performing" vendors actually provide significantly higher profit margins than "Low-Performing" vendors.

Method: Performed an Independent Samples T-Test.

Result: Achieved a T-statistic of -24.95 and a P-value of 0.0000, successfully rejecting the null hypothesis.

Conclusion: Confirmed a statistically significant difference in performance, justifying a shift in procurement focus toward top-tier vendors.

4. Vendor Pricing Optimization
Analyzed aggregated data to identify outliers where high freight costs or low margins were leaking revenue.

Established a framework for optimizing vendor selection based on a balance of volume and margin.

Project Structure
Plaintext
├── Analysis of vendor dataset.ipynb  # Statistical testing & deep dive
├── eda.ipynb                         # Initial data exploration & SQL ingestion
├── data/                             # (Optional) CSV source files
└── README.md
📊 Key Insight
The analysis proved that vendor performance isn't just about sales volume; top-performing vendors maintain significantly higher profit margins, even when accounting for overheads like freight, which was validated through rigorous T-testing.

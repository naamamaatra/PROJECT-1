# 📊 DecodeLabs Data Analytics Internship – Batch 2026

This repository contains the projects completed as part of the **DecodeLabs Data Analytics Internship Program (Batch 2026)**. The projects focus on data cleaning, exploratory data analysis (EDA), and deriving meaningful insights from real-world datasets using Python.

---

## 🚀 Project 1 – Data Cleaning

### 📌 Objective

The objective of this project is to clean and prepare raw sales data for analysis by handling missing values, removing duplicates, standardizing text data, correcting date formats, and generating a clean dataset.

### 🛠️ Technologies Used

* Python
* Pandas

### 📂 Files

* `raw_data.csv` – Original dataset
* `clean_data.py` – Data cleaning script
* `cleaned_data.csv` – Cleaned dataset

### ✅ Tasks Performed

* Loaded raw dataset using Pandas
* Identified missing values
* Filled missing numerical values using median
* Filled missing categorical values using mode
* Removed duplicate rows
* Removed duplicate Order IDs
* Standardized text formatting
* Corrected inconsistent city names
* Converted dates into a standard format
* Fixed numeric data types
* Exported cleaned dataset

### 📈 Outcome

Generated a cleaned dataset (`cleaned_data.csv`) ready for analysis and visualization.

---

# 📊 Project 2 – Exploratory Data Analysis (EDA)

### 📌 Objective

Perform exploratory data analysis on retail sales data to identify trends, customer behavior, revenue patterns, and business insights.

### 🛠️ Technologies Used

* Python
* Pandas
* Matplotlib
* Seaborn

### 📂 Files

* `retail_sales_data.csv`
* `eda_analysis.py`
* Generated chart images

### 🔍 Analysis Performed

#### Data Inspection

* Dataset shape
* Missing value analysis
* Duplicate row detection

#### Descriptive Statistics

* Mean
* Median
* Minimum and Maximum values
* Standard Deviation
* Total Revenue

#### Revenue Analysis

* Revenue by Product Category
* Revenue by City
* Monthly Revenue Trend

#### Outlier Detection

* IQR (Interquartile Range) Method
* Boxplot Visualization

#### Correlation Analysis

* Correlation Matrix
* Heatmap Visualization

### 📊 Visualizations Generated

| Chart                        | Description                 |
| ---------------------------- | --------------------------- |
| 01_revenue_by_category.png   | Revenue by Product Category |
| 02_revenue_by_city.png       | Revenue by City             |
| 03_monthly_revenue_trend.png | Monthly Revenue Trend       |
| 04_outlier_boxplot.png       | Outlier Detection           |
| 05_correlation_heatmap.png   | Correlation Analysis        |

### 📌 Key Insights

* Electronics generated the highest revenue among all categories.
* Average order value was significantly higher than the median order value, indicating a right-skewed distribution.
* High-value transactions contributed heavily to total revenue.
* Customer ratings were generally positive across categories.
* Revenue patterns varied across cities and product categories.

---

## 📷 Sample Output

The project automatically generates charts and saves them as PNG files for reporting and visualization purposes.

---

## ▶️ How to Run

### Install Required Libraries

```bash
pip install pandas matplotlib seaborn
```

### Run Data Cleaning Project

```bash
python clean_data.py
```

### Run EDA Project

```bash
python eda_analysis.py
```

---

## 📁 Repository Structure

```text
DecodeLabs-Data-Analytics/
│
├── Project-1-Data-Cleaning/
│   ├── raw_data.csv
│   ├── clean_data.py
│   └── cleaned_data.csv
│
├── Project-2-EDA/
│   ├── retail_sales_data.csv
│   ├── eda_analysis.py
│   ├── 01_revenue_by_category.png
│   ├── 02_revenue_by_city.png
│   ├── 03_monthly_revenue_trend.png
│   ├── 04_outlier_boxplot.png
│   └── 05_correlation_heatmap.png
│
└── README.md
```

---

## 🎯 Internship Learning Outcomes

Through these projects, I gained practical experience in:

* Data Cleaning and Preparation
* Exploratory Data Analysis (EDA)
* Descriptive Statistics
* Data Visualization
* Outlier Detection
* Correlation Analysis
* Business Insight Generation
* Python for Data Analytics

---

## 👨‍💻 Author

**G N Nagaraj**
you found this project useful, feel free to star the repository.

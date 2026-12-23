# 📱 Indian Smartphone Price Analysis | Python & Streamlit

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-purple)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-red)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-blue)
![Status](https://img.shields.io/badge/Project-Completed-success)

## 📌 Project Overview

**Indian Smartphone Price Analysis** is an interactive Data Analytics project developed using Python, Pandas, NumPy, Plotly and Streamlit.

The main purpose of this project is to analyze smartphone prices and specifications available in the Indian market. It provides an interactive web application where users can explore smartphone brands, compare prices, filter smartphones based on budget, examine specifications and understand different pricing patterns.

The project combines data analysis and interactive visualization to convert raw smartphone information into meaningful insights.

Users can interact with different application components such as buttons, checkboxes, dropdown menus, sliders, search fields, charts and statistical summaries.

## 🎯 Project Objectives

The major objectives of this project are:

1. Analyze smartphone prices across different brands.
2. Explore smartphone specifications and available models.
3. Compare prices between multiple smartphone brands.
4. Filter smartphones based on user-selected budgets.
5. Understand the relationship between RAM and smartphone prices.
6. Analyze smartphone price distributions.
7. Identify possible price outliers.
8. Examine correlations between numerical smartphone features.
9. Generate meaningful business insights from the analysis.
10. Develop an interactive dashboard using Streamlit.

---

## 🛠️ Technologies and Tools Used

| Technology | Purpose |
|---|---|
| Python | Programming and data analysis |
| Pandas | Data cleaning, manipulation and analysis |
| NumPy | Numerical computations |
| Plotly Express | Interactive charts and visualizations |
| Streamlit | Development of the interactive web application |
| VS Code | Code development |
| Git & GitHub | Version control and project hosting |

---

## 📂 Dataset Description

**Dataset Name:** Indian Smartphone Price Analysis Cleaned Dataset

The dataset contains information about smartphones available in the Indian market.

The dataset is used to explore smartphone prices, brand comparisons and technical specifications.

### Dataset Features

| Column Name | Description |
|---|---|
| Brand | Name of the smartphone manufacturer |
| Model | Smartphone model name |
| RAM | Available RAM capacity |
| Color | Smartphone colour |
| Storage | Internal storage capacity |
| Price | Smartphone selling price in INR |
| Display | Smartphone display information |
| Processor | Processor specifications |
| Warranty | Product warranty information |
| Battery | Battery capacity |

**Note:** The dataset is pre-cleaned and loaded directly into the Streamlit application.

---

# 🔄 Project Workflow

The project follows the below workflow:

### Step 1: Data Collection

Smartphone information is collected to create a dataset containing different brands, models, prices and specifications.

### Step 2: Data Cleaning

The collected dataset is prepared for analysis.

The cleaning process can include:

- Handling missing values.
- Removing duplicate records.
- Standardizing column values.
- Converting price and numerical fields into appropriate data types.
- Removing unwanted characters from numerical information.
- Preparing the cleaned dataset for analysis.

### Step 3: Data Loading

The cleaned CSV dataset is loaded into Python using Pandas.

```python
import pandas as pd

df = pd.read_csv("Indian_Smartphone_Price_Analysis_Cleaned.csv")
```

### Step 4: Data Analysis

Pandas and NumPy are used to perform:

- Brand-wise analysis.
- Price comparisons.
- Statistical analysis.
- Grouping and aggregation.
- Correlation analysis.
- Feature exploration.

### Step 5: Data Visualization

Plotly Express and Streamlit visualization functions are used to create:

- Bar charts.
- Line charts.
- Histograms.
- Box plots.
- Scatter plots.
- Correlation heatmaps.

### Step 6: Dashboard Development

Streamlit is used to create an interactive application with different sections for smartphone exploration and analysis.

### Step 7: Business Insights

The final results are interpreted to understand smartphone pricing patterns, brand differences and relationships between specifications and prices.

---

# 🖥️ Application Interface and Features

The application contains 17 major analysis sections. Each section provides different functionality to explore the smartphone dataset.

## 🏠 Welcome Page

**What the interface shows:**

- Project title: Indian Smartphone Price Analysis.
- Welcome message.
- Introduction to smartphone analytics.
- Technologies used in the project.
- About the project section.

The welcome page introduces users to the application and explains its purpose.

## 1️⃣ Smartphone Details

**What the interface shows:**

- A button named `Show Smartphone Details`.
- Complete smartphone dataset in tabular format.

**How it works:**

1. Open the Smartphone Details section.
2. Click the Show Smartphone Details button.
3. The application displays all available smartphone records.

**Purpose:** Allows users to explore the complete dataset.

## 2️⃣ Smartphone Brands

**What the interface shows:**

- Checkbox to display smartphone brands.
- List of unique smartphone brands.
- Total number of unique brands.

**How it works:**

1. Select the Show All Smartphone Brands checkbox.
2. The application displays available brands.
3. The total number of unique brands is displayed.

**Purpose:** Understand the number and variety of smartphone manufacturers in the dataset.

## 3️⃣ Smartphone Brand Details

**What the interface shows:**

- Dropdown menu to select a smartphone brand.
- Table containing the selected brand's smartphone details.

**How it works:**

1. Select a brand from the dropdown menu.
2. The application filters the dataset.
3. All available smartphone models belonging to the selected brand are displayed.

**Purpose:** Explore individual brands and their available smartphone models.

## 4️⃣ Smartphone Brand Comparison

**What the interface shows:**

- Multi-select dropdown menu.
- Selected smartphone brands.
- Comparison table containing the selected brands' records.

**How it works:**

1. Select one or more smartphone brands.
2. The application filters records using the selected brands.
3. The matching smartphone details are displayed.

**Purpose:** Compare smartphone information across multiple manufacturers.

## 5️⃣ Smartphone Budget Analysis

**What the interface shows:**

- Interactive price slider.
- Selected budget amount.
- List of smartphones available within the selected budget.

**How it works:**

1. Move the slider to select your preferred budget.
2. The application filters smartphones based on the selected price.
3. Smartphones priced at or below the selected budget are displayed.

**Purpose:** Help users explore smartphones based on their budget.

## 6️⃣ Search Smartphone by Brand and Model

**What the interface shows:**

- Brand input field.
- Model input field.
- Search button.
- Matching smartphone records.

**How it works:**

1. Enter the smartphone brand.
2. Enter the exact smartphone model.
3. Click the Search button.
4. The application displays matching records.

**Purpose:** Find a particular smartphone using its brand and model.

## 7️⃣ Smartphone Price Statistics

**What the interface shows:**

- Expandable section named View Price Description.
- Statistical summary of smartphone prices.

**Statistical information includes:**

- Count.
- Mean.
- Standard deviation.
- Minimum price.
- 25th percentile.
- 50th percentile.
- 75th percentile.
- Maximum price.

**Purpose:** Understand the overall statistical distribution of smartphone prices.

## 8️⃣ Smartphone Statistics

**What the interface shows:**

Three statistical metric cards:

1. Total Mobiles – Total number of smartphone records.
2. Total Brands – Number of unique smartphone brands.
3. Average Price – Average smartphone price.

**Purpose:** Provides a quick overview of the dataset using important numerical indicators.

## 9️⃣ Smartphone Brand Analysis

**Visualization:** Bar Chart

**What the interface shows:**

- Smartphone brands on the chart.
- Number of smartphone records for each brand.
- Brand-wise comparison using a bar chart.

**Purpose:** Identify which brands have more smartphone models represented in the dataset.

## 🔟 Smartphone Price Analysis

**Visualization:** Line Chart

**What the interface shows:**

- Smartphone brands.
- Average price for each brand.
- Brand-wise average price comparison.

**Analysis:** The average price is calculated using the Pandas `groupby()` and `mean()` functions.

**Purpose:** Understand differences in average smartphone prices across brands.

## 1️⃣1️⃣ Smartphone Price Distribution

**Visualization:** Histogram

**What the interface shows:**

- Smartphone prices along the X-axis.
- Frequency of smartphones along the Y-axis.
- Distribution of smartphone prices using 20 bins.

**Purpose:** Understand how smartphone prices are distributed across different price ranges.

## 1️⃣2️⃣ Smartphone Price Outlier Analysis

**Visualization:** Box Plot

**What the interface shows:**

- Median smartphone price.
- Lower and upper quartiles.
- Price distribution.
- Potential outlier values.

**Purpose:** Identify unusually high or low smartphone prices compared with the overall price distribution.

## 1️⃣3️⃣ Smartphone Price vs RAM

**Visualization:** Scatter Plot

**What the interface shows:**

- RAM capacity on the X-axis.
- Smartphone price on the Y-axis.
- Individual data points representing smartphone records.

**Purpose:** Explore whether smartphones with higher RAM capacities tend to have higher prices.

## 1️⃣4️⃣ Smartphone Feature Correlation Analysis

**Visualization:** Correlation Heatmap

**What the interface shows:**

- Numerical dataset features.
- Correlation coefficients.
- Colour-coded relationships between numerical variables.

**How it works:**

1. Select numerical columns using `select_dtypes()`.
2. Calculate correlations using `corr()`.
3. Generate a heatmap using Plotly Express `imshow()`.

**Purpose:** Understand positive and negative relationships between numerical smartphone features.

## 1️⃣5️⃣ Final Conclusion

**What the interface shows:**

A summary of the project outcomes:

- Compare smartphone brands and prices.
- Understand price distributions.
- Identify possible price outliers.
- Explore relationships between smartphone features.
- Support data-driven purchasing and business decisions.

## 1️⃣6️⃣ Business Predictions

**What the interface shows:**

Five expected business trends:

1. Higher smartphone specifications may be associated with higher prices.
2. Different brands may follow different pricing strategies.
3. Budget and mid-range smartphones may attract price-conscious customers.
4. Premium smartphones may target customers looking for advanced features.
5. Smartphone prices may change with market demand and competition.

**Note:** These are expected business trends and not predictions generated by a trained machine learning model.

## 1️⃣7️⃣ Business Recommendations

**What the interface shows:**

Five recommendations based on the project analysis:

1. Customers should compare smartphone prices and specifications before purchasing.
2. Companies should monitor competitor pricing.
3. Manufacturers should focus on customer requirements.
4. Marketing teams should identify popular price segments.
5. Analysts should regularly update smartphone data.

## 🎉 Thank You Section

The final section displays a thank-you message and summarizes the purpose of the project:

**Turning Smartphone Data into Meaningful Insights.**

---

# 📊 Key Analytical Techniques Used

| Analytical Technique | Python Function | Application |
|---|---|---|
| Unique Values | `unique()` | Find unique brands |
| Unique Count | `nunique()` | Count smartphone brands |
| Filtering | Boolean indexing | Filter smartphones |
| Multiple Filtering | `isin()` | Compare selected brands |
| Descriptive Statistics | `describe()` | Analyze prices |
| Aggregation | `groupby()` | Calculate average prices |
| Frequency Analysis | `value_counts()` | Analyze brand counts |
| Correlation | `corr()` | Study feature relationships |
| Numerical Selection | `select_dtypes()` | Select numerical columns |

---

# ⚙️ Installation and Execution Guide

Follow these steps to download and run the project on your local system.

### Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

Verify the installation:

```bash
python --version
```

### Step 2: Clone the GitHub Repository

Open Command Prompt or VS Code terminal.

```bash
git clone https://github.com/vedavedyaram/Indian-Smartphone-Price-Analysis.git
```

### Step 3: Navigate to the Project Folder

```bash
cd Indian-Smartphone-Price-Analysis
```

### Step 4: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 5: Activate the Virtual Environment

**For Windows:**

```bash
venv\Scripts\activate
```

**For macOS/Linux:**

```bash
source venv/bin/activate
```

### Step 6: Install Required Libraries

Install all dependencies using the requirements file.

```bash
pip install -r requirements.txt
```

### Step 7: Verify Project Files

Make sure the project folder contains:

```text
main.py
Indian_Smartphone_Price_Analysis_Cleaned.csv
requirements.txt
README.md
```

**Important:** The CSV filename must match the filename used in `main.py`.

### Step 8: Run the Streamlit Application

Execute the following command:

```bash
streamlit run main.py
```

### Step 9: Open the Application

After executing the command, Streamlit starts the local web server.

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

The Indian Smartphone Price Analysis application will open in your browser.

### Step 10: Explore the Dashboard

- View complete smartphone details.
- Select smartphone brands.
- Compare multiple brands.
- Apply budget filters.
- Search for specific smartphone models.
- Explore statistical summaries.
- Analyze charts and visualizations.
- Understand business insights and recommendations.

---

# 📁 Repository Structure

```text
Indian-Smartphone-Price-Analysis/
│
├── main.py
│
├── Indian_Smartphone_Price_Analysis_Cleaned.csv
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

---

# 🚀 Future Enhancements

The following features can be added to improve the project:

1. **Machine Learning:** Develop a smartphone price prediction model.
2. **Real-Time Data:** Collect updated smartphone pricing information.
3. **Advanced Filtering:** Add filters for RAM, storage, processor and brand.
4. **Price Comparison:** Compare prices across different e-commerce platforms.
5. **Dashboard Improvements:** Add more interactive charts and KPIs.
6. **Market Analysis:** Analyze smartphone pricing trends over time.
7. **Deployment:** Host the application online using Streamlit Community Cloud.

---

# 💼 Skills Demonstrated

Through this project, I demonstrated practical knowledge of:

- Python Programming
- Data Cleaning and Data Preprocessing
- Exploratory Data Analysis (EDA)
- Pandas and NumPy
- Data Visualization
- Statistical Analysis
- Data Filtering and Aggregation
- Streamlit Application Development
- Business Insights and Recommendations
- Git and GitHub

---

# 👨‍💻 Author

**Mundru Veda Vedya Ram**

**Role:** Aspiring Data Analyst

📌 GitHub: https://github.com/vedavedyaram

📌 LinkedIn: https://www.linkedin.com/in/mvvram

---

# ⭐ Conclusion

The Indian Smartphone Price Analysis project demonstrates how Python-based data analytics and interactive visualization can be used to explore smartphone pricing and specifications.

By combining data analysis, statistical techniques and an interactive Streamlit application, this project provides a convenient way to understand smartphone brands, pricing patterns and feature relationships.

**Thank you for visiting my project!**

If you find this project useful, consider giving it a ⭐ on GitHub.

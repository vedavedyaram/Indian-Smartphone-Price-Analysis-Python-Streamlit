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

- Expandable section named View Price

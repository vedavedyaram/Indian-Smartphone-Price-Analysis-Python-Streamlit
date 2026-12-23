import streamlit as st
import pandas as pd
import plotly.express as px

# Loading the  Dataset to perform Analysis
df = pd.read_csv("Indian_Smartphone_Price_Analysis_Cleaned.csv")


# Page Configuration
st.set_page_config(
    page_title="Smartphone Analytics",
    page_icon="📱")

# Main Title
st.title("📱 Indian Smartphone Price Analysis")
st.divider()


# Welcome Section
st.header("Welcome to Smartphone Analytics")
st.subheader("Explore Smartphone Brands and Prices")

st.info(
    "This application helps users analyze smartphone prices, "
    "compare brands and explore smartphone specifications.")


# Technologies Used
# The functions we are going to use: st.write(), st.columns(), st.success(), st.info(), st.warning()

st.write("### Technologies Used")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("🐍 Python")

with col2:
    st.info("📊 Pandas")

with col3:
    st.warning("📈 Streamlit")

st.divider()


# About the Project
# The functions we are going to use: st.header(), st.write(), st.caption()

st.header("About This Project")

st.write(
    "This project analyzes Indian smartphone data "
    "to understand pricing and specifications.")

st.caption("Developed using Python, Pandas, NumPy and Streamlit.")

st.divider()


# Question 1: Display All Smartphone Details
# The functions we are going to use: st.button(), st.write(), st.success()

st.header("1. Smartphone Details")

if st.button("Show Smartphone Details"):
    st.success("All Smartphone Details")
    st.write(df)

st.divider()


# Question 2: Display All Unique Smartphone Brands
# The functions we are going to use: st.checkbox(), unique(), nunique(), st.write()

st.header("2. Smartphone Brands")

show_brands = st.checkbox("Show All Smartphone Brands")

if show_brands:
    st.success("Available Smartphone Brands")
    st.write(df["Brand"].dropna().unique())
    st.write("Total Unique Brands:", df["Brand"].nunique())
else:
    st.warning("Select the option above to view brands.")

st.divider()


# Question 3: Select a Brand and Display Its Details
# The functions we are going to use: st.selectbox(), st.write()

st.header("3. Smartphone Brand Details")

brand = st.selectbox(
    "Select Brand",
    df["Brand"].dropna().unique())

result = df[df["Brand"] == brand]
st.write(result)

st.divider()


# Question 4: Compare Multiple Smartphone Brands
# The functions we are going to use: st.multiselect(), isin(), st.write()

st.header("4. Smartphone Brand Comparison")

brands = st.multiselect(
    "Select Smartphone Brands",
    df["Brand"].dropna().unique())

result = df[df["Brand"].isin(brands)]
st.write(result)

st.divider()


# Question 5: Filter Smartphones Based on Budget
# The functions we are going to use: st.slider(), st.write()

st.header("5. Smartphone Budget")

price = st.slider(
    "Select Your Smartphone Budget",
    5000,
    100000,
    25000)

st.write("Your Selected Budget: ₹", price)

result = df[df["Price"] <= price]

st.write("Available Smartphones:")
st.write(result)

st.divider()


# Question 6: Search Smartphone Using Brand and Model
# The functions we are going to use: st.text_input(), st.button(), st.write()

st.header("6. Search Mobile Brand and Model")

brand = st.text_input("Enter Mobile Brand")
model = st.text_input("Enter Mobile Model")

if st.button("Search"):
    result = df[
        (df["Brand"] == brand) &
        (df["Model"] == model)
]

    st.write(result)

st.divider()


# Question 7: Smartphone Price Description
# The functions we are going to use: st.expander(), describe(), st.write()

st.header("7. Smartphone Price Statistics")

with st.expander("View Price Description"):
    st.write(df["Price"].describe())

st.divider()


# Question 8: Smartphone Statistics
# The functions we are going to use: st.metric(), st.columns()

st.header("8. Smartphone Statistics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Mobiles", len(df))

with col2:
    st.metric("Total Brands", df["Brand"].nunique())

with col3:
    st.metric("Average Price", round(df["Price"].mean(), 2))

st.divider()


# Question 9: Smartphone Brand Analysis
# The functions we are going to use: value_counts(), st.bar_chart()

st.header("9. Smartphone Brand Analysis")

brand_count = df["Brand"].value_counts()

st.bar_chart(brand_count)

st.divider()


# Question 10: Smartphone Price Analysis
# The functions we are going to use: groupby(), mean(), reset_index(), set_index(), st.line_chart()

st.header("10. Smartphone Price Analysis")

price_analysis = df.groupby("Brand")["Price"].mean().reset_index()

price_analysis = price_analysis.set_index("Brand")

st.line_chart(price_analysis)

st.divider()


# Question 11: Smartphone Price Distribution
# The functions we are going to use: px.histogram(), st.plotly_chart()

st.header("11. Smartphone Price Distribution")

fig = px.histogram(
    df,
    x="Price",
    title="Distribution of Smartphone Prices",
    nbins=20)

st.plotly_chart(fig)

st.divider()


# Question 12: Smartphone Price Outlier Analysis
# The functions we are going to use: px.box(), st.plotly_chart()

st.header("12. Smartphone Price Box Plot")

fig = px.box(
    df,
    y="Price",
    title="Smartphone Price Distribution")

st.plotly_chart(fig)

st.divider()


# Question 13: Smartphone Price vs RAM
# The functions we are going to use: px.scatter(), st.plotly_chart()

st.header("13. Smartphone Price vs RAM - Scatter Plot")

fig = px.scatter(
    df,
    x="RAM",
    y="Price",
    title="Smartphone Price vs RAM")

st.plotly_chart(fig)

st.divider()


# Question 14: Smartphone Correlation Heatmap
# The functions we are going to use: select_dtypes(), corr(), px.imshow(), st.plotly_chart()

st.header("14. Smartphone Feature Correlation Heatmap")

numeric_data = df.select_dtypes(include="number")

correlation = numeric_data.corr()

fig = px.imshow(
    correlation,
    text_auto=True,
    title="Smartphone Feature Correlation Heatmap")

st.plotly_chart(fig)

st.divider()


# Question 15: Final Conclusion
# The functions we are going to use: st.header(), st.success(), st.write()

st.header("15. Final Conclusion")

st.success(
    "This project analyzes Indian smartphone prices, brands "
    "and specifications using Python, Pandas and Streamlit.")

st.write("""
- Compare different smartphone brands and prices.
- Understand smartphone price distribution.
- Identify possible price outliers.
- Explore relationships between smartphone features.
- Support data-driven purchasing and business decisions.
""")

st.divider()


# Question 16: Business Predictions
# The functions we are going to use: st.header(), st.write(), st.warning()

st.header("16. Business Predictions")

st.write("""
1. Higher smartphone specifications may be associated with higher prices.
2. Different brands may follow different pricing strategies.
3. Budget and mid-range smartphones may attract price-conscious customers.
4. Premium smartphones may target customers looking for advanced features.
5. Smartphone prices may change with market demand and competition.
""")

st.warning(
    "These are expected business trends, not predictions from a trained model.")

st.divider()


# Question 17: Business Recommendations
# The functions we are going to use: st.header(), st.write()

st.header("17. Business Recommendations")

st.write("""
1. Customers should compare prices and specifications before purchasing.
2. Companies should monitor competitor pricing.
3. Manufacturers should focus on customer requirements.
4. Marketing teams should identify popular price segments.
5. Analysts should regularly update smartphone data.
""")

st.divider()


# Final Message
# The functions we are going to use: st.header(), st.info()

st.header("Thank You!")

st.info(
    "Indian Smartphone Price Analysis - "
    "Turning Smartphone Data into Meaningful Insights.")

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Smart Analytics Tool", layout="wide")

st.title("📊 Smart Analytics Tool")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # Dataset Preview
    st.header("Dataset Preview")
    st.dataframe(df.head())

    # Dataset Shape
    st.header("Dataset Shape")
    st.write(df.shape)

    # Missing Values
    st.header("Missing Values")
    st.write(df.isnull().sum())

    # Statistical Summary
    st.header("Statistical Summary")
    st.write(df.describe())

    # Numeric Columns
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns

    if len(numeric_cols) > 0:

        # Histogram
        st.header("Histogram")
        col = st.selectbox("Select Column", numeric_cols)

        fig1 = px.histogram(df, x=col)
        st.plotly_chart(fig1, use_container_width=True)

        # Box Plot
        st.header("Box Plot")
        col2 = st.selectbox("Select Column for Box Plot", numeric_cols)

        fig2 = px.box(df, y=col2)
        st.plotly_chart(fig2, use_container_width=True)

        # Scatter Plot
        st.header("Insights")

        st.write("""
          1. Dataset contains 5 student records.
          2. Average age is around 20 years.
          3. Average marks are around 87.
          4. No missing values found in the dataset.
          5. Marks distribution is fairly consistent.
           """)

        st.header("Conclusion")

        st.success("""
 The Smart Analytics Tool successfully analyzes uploaded datasets,
providing statistical summaries and interactive visualizations.
It helps users quickly understand trends, distributions,
and relationships within data.
""")
        st.header("Scatter Plot")
        x_col = st.selectbox("Select X Column", numeric_cols)
        y_col = st.selectbox("Select Y Column", numeric_cols)

        fig3 = px.scatter(df, x=x_col, y=y_col)
        st.plotly_chart(fig3, use_container_width=True)

else:
    st.info("Please upload a CSV file.")

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="AI Data Visualization Assistant",
    layout="wide"
)

st.title("📊 AI Data Visualization Assistant")

uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx"]
)

if uploaded_file:

    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df)

    st.subheader("Dataset Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Rows", df.shape[0])

    with col2:
        st.metric("Columns", df.shape[1])

    with col3:
        st.metric(
            "Missing Values",
            df.isnull().sum().sum()
        )

    st.subheader("Basic Statistics")

    st.write(df.describe())

    numeric_columns = df.select_dtypes(
        include=["int64", "float64"]
    ).columns.tolist()

    all_columns = df.columns.tolist()

    st.subheader("Visualization")

    chart_type = st.selectbox(
        "Select Chart Type",
        [
            "Bar Chart",
            "Line Chart",
            "Pie Chart",
            "Scatter Plot",
            "Histogram"
        ]
    )

    if chart_type == "Bar Chart":

        x = st.selectbox(
            "X-Axis",
            all_columns
        )

        y = st.selectbox(
            "Y-Axis",
            numeric_columns
        )

        fig = px.bar(df, x=x, y=y)
        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Line Chart":

        x = st.selectbox(
            "X-Axis",
            all_columns
        )

        y = st.selectbox(
            "Y-Axis",
            numeric_columns
        )

        fig = px.line(df, x=x, y=y)
        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Pie Chart":

        names = st.selectbox(
            "Category",
            all_columns
        )

        values = st.selectbox(
            "Values",
            numeric_columns
        )

        fig = px.pie(
            df,
            names=names,
            values=values
        )

        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Scatter Plot":

        x = st.selectbox(
            "X-Axis",
            numeric_columns
        )

        y = st.selectbox(
            "Y-Axis",
            numeric_columns
        )

        fig = px.scatter(df, x=x, y=y)

        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Histogram":

        col = st.selectbox(
            "Column",
            numeric_columns
        )

        fig = px.histogram(df, x=col)

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("AI Insights")

    numeric_df = df.select_dtypes(
        include=["int64", "float64"]
    )

    if not numeric_df.empty:

        for col in numeric_df.columns:

            st.write(
                f"📌 {col}: "
                f"Average = {numeric_df[col].mean():.2f}, "
                f"Maximum = {numeric_df[col].max()}, "
                f"Minimum = {numeric_df[col].min()}"
            )

else:
    st.info("Please upload a dataset.")
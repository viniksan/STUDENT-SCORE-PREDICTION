import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Student Performance Dashboard",
    layout="wide"
)

st.title("🎓 Student Performance Dashboard")

uploaded_file = st.file_uploader(
    "Upload Student CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        st.success("File uploaded successfully!")

        # Dataset Preview
        st.subheader("📋 Dataset Preview")
        st.dataframe(df)

        # Column Names
        st.subheader("📌 Available Columns")
        st.write(df.columns.tolist())

        # Statistics
        st.subheader("📊 Dataset Statistics")
        st.write(df.describe())

        # Numeric Columns
        numeric_cols = df.select_dtypes(include="number").columns.tolist()

        if len(numeric_cols) >= 2:

            st.subheader("📈 Generate Graph")

            col1, col2 = st.columns(2)

            with col1:
                x_col = st.selectbox(
                    "Select X-Axis",
                    numeric_cols
                )

            with col2:
                y_col = st.selectbox(
                    "Select Y-Axis",
                    numeric_cols,
                    index=1
                )

            fig, ax = plt.subplots(figsize=(8, 5))

            ax.scatter(df[x_col], df[y_col])

            ax.set_xlabel(x_col)
            ax.set_ylabel(y_col)
            ax.set_title(f"{x_col} vs {y_col}")

            st.pyplot(fig)

        else:
            st.error(
                "Dataset must contain at least 2 numeric columns."
            )

    except Exception as e:
        st.error(f"Error: {e}")

else:
    st.info("Please upload a CSV file to continue.")
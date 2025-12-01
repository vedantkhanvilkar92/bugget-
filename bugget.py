import streamlit as st
import pandas as pd

st.set_page_config(page_title="Budget Data Viewer", page_icon="📊", layout="wide")

st.title("📊 Budget 2014–2025 Viewer")

# Upload CSV
uploaded_file = st.file_uploader("Upload your Budget CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Raw Data")
    st.dataframe(df, use_container_width=True)

    # Show column summary
    st.subheader("📊 Summary Statistics")
    st.write(df.describe(include='all'))

    # Select a numeric column for visualization
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()

    if len(numeric_cols) > 0:
        st.subheader("📈 Column Chart")
        selected_col = st.selectbox("Select a column to plot", numeric_cols)
        st.line_chart(df[selected_col])
    else:
        st.info("No numeric columns available for charting.")
else:
    st.info("Please upload the CSV file to view data.")

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(layout="wide")

st.title("Data Analysis App (Upload Any CSV)")

st.write("Upload any CSV file and see basic analysis")

file = st.file_uploader("Upload CSV file", type=["csv"])

if file is not None:

    df = pd.read_csv(file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Column Names")
    st.write(list(df.columns))

    # numeric columns only
    numeric_cols = df.select_dtypes(include=['int64','float64']).columns

    if len(numeric_cols) > 0:

        st.subheader("Select column for analysis")

        column = st.selectbox("Choose numeric column", numeric_cols)

        st.subheader("Histogram")

        fig1 = plt.figure()
        plt.hist(df[column], bins=30)
        plt.xlabel(column)

        st.pyplot(fig1)

        st.subheader("Box Plot")

        fig2 = plt.figure()
        sns.boxplot(x=df[column])

        st.pyplot(fig2)

    else:

        st.warning("No numeric columns found for graph")

    st.success("File processed successfully")

   


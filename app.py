import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Student Performance Analyzer", layout="wide")

st.title("📊 Student Performance Data Analyzer")

# Load dataset
df = pd.read_csv("student-mat.csv", sep=";")

# Sidebar filters
st.sidebar.header("Filters")
gender = st.sidebar.selectbox("Select Gender", ["All"] + list(df["sex"].unique()))

if gender != "All":
    df = df[df["sex"] == gender]

# Dataset preview
st.subheader("Dataset Preview")
st.dataframe(df.head())

# Statistics
st.subheader("Statistical Summary")
st.write(df.describe())

# Feature Engineering
df["performance_score"] = (
    0.5 * df["G3"] +
    0.3 * (df["studytime"] * 5) +
    0.2 * (20 - df["absences"])
)

st.subheader("Performance Score Preview")
st.write(df[["G3","studytime","absences","performance_score"]].head())

# Charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Grade Distribution")
    fig, ax = plt.subplots()
    sns.histplot(df["G3"], bins=20, kde=True)
    st.pyplot(fig)

with col2:
    st.subheader("Study Time vs Grade")
    fig2, ax2 = plt.subplots()
    sns.boxplot(data=df, x="studytime", y="G3")
    st.pyplot(fig2)
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Hospital Dashboard", layout="wide")
st.title("Hospital Management Dashboard")
st.markdown("### Clean Analytics Dashboard for Patient Data")

df = pd.read_csv("lab6_CSV.csv")

st.sidebar.header("Filters")
department = st.sidebar.multiselect(
    "Department",
    df["Department"].unique(),
    default=df["Department"].unique()
)
admission_type = st.sidebar.multiselect(
    "Admission Type",
    df["Admission_Type"].unique(),
    default=df["Admission_Type"].unique()
)
bill_range = st.sidebar.slider(
    "Bill Amount Range",
    int(df["Bill_Amount"].min()),
    int(df["Bill_Amount"].max()),
    (int(df["Bill_Amount"].min()), int(df["Bill_Amount"].max()))
)

filtered_df = df[
    (df["Department"].isin(department)) &
    (df["Admission_Type"].isin(admission_type)) &
    (df["Bill_Amount"].between(bill_range[0], bill_range[1]))
]

st.markdown("## Key Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("Total Patients", len(filtered_df))
col2.metric("Avg Bill", f"₹{filtered_df['Bill_Amount'].mean():.0f}")
col3.metric("Avg Stay (Days)", f"{filtered_df['Stay_Days'].mean():.1f}")

st.markdown("## Patient Records")
st.dataframe(filtered_df, use_container_width=True)

st.markdown("## Visual Analytics")
col4, col5 = st.columns(2)

with col4:
    st.subheader("Avg Bill by Department")
    fig, ax = plt.subplots()
    filtered_df.groupby("Department")["Bill_Amount"].mean().plot(
        kind="bar", ax=ax, color="skyblue"
    )
    ax.set_ylabel("Average Bill")
    st.pyplot(fig)

with col5:
    st.subheader("Department Share")
    fig2, ax2 = plt.subplots()
    filtered_df["Department"].value_counts().plot(
        kind="pie", autopct="%1.1f%%", ax=ax2
    )
    ax2.set_ylabel("")
    st.pyplot(fig2)

col6, col7 = st.columns(2)

with col6:
    st.subheader("Bill Distribution")
    fig3, ax3 = plt.subplots()
    sns.histplot(filtered_df["Bill_Amount"], kde=True, ax=ax3)
    st.pyplot(fig3)

with col7:
    st.subheader("Stay vs Bill")
    fig4, ax4 = plt.subplots()
    sns.scatterplot(
        data=filtered_df,
        x="Stay_Days",
        y="Bill_Amount",
        hue="Department",
        ax=ax4
    )
    st.pyplot(fig4)

st.markdown("## Export Data")
csv = filtered_df.to_csv(index=False)
st.download_button(
    "⬇ Download Filtered Data",
    data=csv,
    file_name="lab6_CSV.csv",
    mime="text/csv"
)
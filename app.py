import streamlit as st
import pandas as pd

df = pd.read_csv("Data/flights_clean.csv")

st.title("Virginia/DC Flight Dashboard")
st.write("Group 9 - Ethan, Zion, Yusuf, Felipe")
st.write("Explore flight delays and cancellations across the Virginia/DC region.")

# Filters
airport = st.sidebar.multiselect(
    "Select Airport",
    sorted(df["Origin"].unique()),
    default=sorted(df["Origin"].unique())
)

airline = st.sidebar.multiselect(
    "Select Airline",
    sorted(df["Carrier"].dropna().unique()),
    default=sorted(df["Carrier"].dropna().unique())
)

filtered = df[
    (df["Origin"].isin(airport)) &
    (df["Carrier"].isin(airline))
]

if filtered.empty:
    st.warning("Please select an airport and airline.")
    st.stop()

# Summary statistics
completed = filtered[filtered["ArrDelay"].notna()]

on_time = (completed["ArrDelay"] < 15).mean() * 100
cancelled = filtered["Cancelled"].mean() * 100

col1, col2, col3 = st.columns(3)

col1.metric("Total Flights", len(filtered))
col2.metric("On-Time Rate", f"{on_time:.2f}%")
col3.metric("Cancellation Rate", f"{cancelled:.2f}%")

# Chart 1
st.subheader("On-Time Arrival Rate by Airport")

on_time_chart = completed.groupby("Origin")["ArrDelay"].apply(
    lambda x: (x < 15).mean() * 100
)

st.bar_chart(on_time_chart)

# Chart 2
st.subheader("Cancellation Rate by Airport")

cancel_chart = filtered.groupby("Origin")["Cancelled"].mean() * 100

st.bar_chart(cancel_chart)

# Summary table
st.subheader("Airport Summary")

summary = pd.DataFrame({
    "Total Flights": filtered.groupby("Origin").size(),
    "On-Time Rate (%)": on_time_chart,
    "Cancellation Rate (%)": cancel_chart,
    "Average Arrival Delay": completed.groupby("Origin")["ArrDelay"].mean()
})

st.dataframe(summary.round(2))

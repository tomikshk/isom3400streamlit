import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(page_title="Your Name's Sales Dashboard", layout="wide")

# Title with your name
st.title("Your Name's Sales Dashboard")
st.markdown("A personalized sales performance overview.")

# --- Sample Data ---
np.random.seed(42)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
sales = np.random.randint(5000, 20000, size=12)
df = pd.DataFrame({"Month": months, "Sales ($)": sales})

# --- KPI Metrics ---
st.subheader("Key Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${df['Sales ($)'].sum():,}")
col2.metric("Average Monthly Sales", f"${int(df['Sales ($)'].mean()):,}")
col3.metric("Best Month", df.loc[df['Sales ($)'].idxmax(), 'Month'])

# --- Bar Chart ---
st.subheader("Monthly Sales Performance")
fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(df["Month"], df["Sales ($)"], color="steelblue")
ax.set_xlabel("Month")
ax.set_ylabel("Sales ($)")
ax.set_title("Monthly Sales")
st.pyplot(fig)

# --- Raw Data Table ---
st.subheader("Raw Data")
st.dataframe(df, use_container_width=True)

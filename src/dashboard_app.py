import streamlit as st
import pandas as pd

st.set_page_config(page_title="Daxwell Operational Analytics", layout="wide")

st.title("📦 Daxwell Operational Analytics & Agentic Control Center")
st.markdown("Automated supply chain monitoring, PySpark processing, and AI exception handling.")

col1, col2, col3 = st.columns(3)
col1.metric("Total Active Orders", "1,420", "+5.2%")
col2.metric("Operational Anomaly Rate", "2.1%", "-0.4%")
col3.metric("AI Agent Status", "Active", "Healthy")

st.divider()

st.subheader("🔍 Detected Operational Anomalies")
df = pd.DataFrame({
    'Order ID': ['ORD-9021', 'ORD-4412', 'ORD-8819'],
    'Supplier': ['Acro Logistics', 'Pacific Supply', 'TexCorp'],
    'Anomaly Type': ['Price Spike (+28%)', 'Shipping Delay (+7 days)', 'Inventory Discrepancy'],
    'Cost Impact': ['$12,400', '$5,200', '$1,800'],
    'Risk Level': ['High', 'Medium', 'Low']
})
st.dataframe(df, use_container_width=True)

st.divider()

st.subheader("🤖 Agentic AI Resolution Workflow")
st.success("Agent Executed: Flagged ORD-9021. Generated supplier warning draft and adjusted reorder points.")

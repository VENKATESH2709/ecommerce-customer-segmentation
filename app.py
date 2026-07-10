import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="E-Commerce Customer Segmentation", layout="wide")

st.title("🛒 E-Commerce Customer Segmentation & Retention Analysis")
st.markdown("Analysis of the **Olist Brazilian E-Commerce dataset** (~93K customers) using RFM scoring, K-Means clustering, and cohort retention.")

rfm_df = pd.read_csv('rfm_segments.csv')
retention_pct = pd.read_csv('retention_heatmap.csv', index_col=0)

col1, col2, col3 = st.columns(3)
col1.metric("Total Customers", f"{len(rfm_df):,}")
col2.metric("One-Time Buyers", f"{(rfm_df['frequency']==1).mean()*100:.1f}%")
col3.metric("Avg Order Value", f"₹{rfm_df['monetary'].mean():.2f}")

st.header("Customer Segments (Rule-Based)")
seg_counts = rfm_df['segment'].value_counts()
fig1, ax1 = plt.subplots(figsize=(8, 4))
seg_counts.plot(kind='barh', ax=ax1, color='steelblue')
ax1.set_xlabel("Number of Customers")
st.pyplot(fig1)

st.header("K-Means Clusters: Recency vs Monetary")
fig2, ax2 = plt.subplots(figsize=(10, 6))
colors = {'Recent Customers': 'green', 'Aging Low-Spend': 'orange',
          'Deeply Dormant': 'gray', 'High-Value Lapsing': 'red'}
for name, group in rfm_df.groupby('cluster_name'):
    ax2.scatter(group['recency_days'], group['monetary'],
                label=name, alpha=0.4, s=15, color=colors.get(name, 'blue'))
ax2.set_xlabel("Recency (days since last purchase)")
ax2.set_ylabel("Monetary (total spend)")
ax2.legend()
st.pyplot(fig2)

st.header("Monthly Cohort Retention Heatmap")
fig3, ax3 = plt.subplots(figsize=(14, 7))
sns.heatmap(retention_pct, annot=True, fmt='.0f', cmap='YlOrRd_r', vmin=0, vmax=20, ax=ax3)
ax3.set_xlabel("Months Since First Purchase")
ax3.set_ylabel("Cohort Month")
st.pyplot(fig3)

st.header("🔍 Look Up a Customer Segment")
selected_segment = st.selectbox("Choose a segment", rfm_df['segment'].unique())
st.dataframe(rfm_df[rfm_df['segment'] == selected_segment][
    ['customer_unique_id', 'recency_days', 'frequency', 'monetary', 'cluster_name']
].head(20))

st.markdown("---")
st.markdown("**Key Finding:** 97% of Olist customers purchase only once — retention is near-zero across all cohorts. Growth is acquisition-driven, not repeat-purchase-driven. The small 'High-Value Lapsing' segment (high spend, going quiet) is the highest-priority group for win-back campaigns.")
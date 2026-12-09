import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# 1. Page Config & Custom CSS
st.set_page_config(
    page_title="Telecom Customer Churn Analytics",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .block-container { padding-top: 1.5rem; padding-bottom: 2rem; }
    div[data-testid="stMetric"] {
        background-color: #f8f9fa;
        border: 1px solid #e9ecef;
        padding: 15px 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.04);
    }
    div[data-testid="stMetric"] label { font-size: 0.9rem; color: #555; }
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] { font-size: 1.8rem; font-weight: 700; color: #1f2937; }
</style>
""", unsafe_allow_html=True)

# 2. Data Loading & Cleaning
@st.cache_data
def load_data():
    df = pd.read_csv('Customer Churn.csv')
    df['TotalCharges'] = df['TotalCharges'].replace(" ", "0").astype(float)
    df['SeniorCitizenType'] = df['SeniorCitizen'].apply(lambda x: "No" if x == 0 else "Yes")
    return df

df = load_data()

# 3. Sidebar Filters
st.sidebar.title("🎛️ Dashboard Filters")
contract_sel = st.sidebar.multiselect("Contract Type", options=df['Contract'].unique(), default=df['Contract'].unique())
internet_sel = st.sidebar.multiselect("Internet Service", options=df['InternetService'].unique(), default=df['InternetService'].unique())
senior_sel = st.sidebar.multiselect("Senior Citizen", options=df['SeniorCitizenType'].unique(), default=df['SeniorCitizenType'].unique())
tenure_range = st.sidebar.slider("Tenure (Months)", int(df['tenure'].min()), int(df['tenure'].max()), (int(df['tenure'].min()), int(df['tenure'].max())))

fdf = df[
    (df['Contract'].isin(contract_sel)) &
    (df['InternetService'].isin(internet_sel)) &
    (df['SeniorCitizenType'].isin(senior_sel)) &
    (df['tenure'].between(tenure_range[0], tenure_range[1]))
]

if fdf.empty:
    st.warning("Selected filters ke liye koi data nahi mila. Filters reset karein.")
    st.stop()

# 4. Header & KPI Cards
st.title("📡 Telecom Customer Churn Analytics")
st.caption("Interactive Exploratory Data Analysis (EDA) • Hover over any chart for exact figures")

total_cust = len(fdf)
churned = len(fdf[fdf['Churn'] == 'Yes'])
retained = len(fdf[fdf['Churn'] == 'No'])
churn_rate = (churned / total_cust) * 100
avg_monthly = fdf['MonthlyCharges'].mean()
avg_tenure = fdf['tenure'].mean()

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total Customers", f"{total_cust:,}")
k2.metric("Churned (Yes)", f"{churned:,}", delta=f"{churn_rate:.1f}% Rate", delta_color="inverse")
k3.metric("Retained (No)", f"{retained:,}")
k4.metric("Avg Monthly Bill", f"${avg_monthly:.2f}")
k5.metric("Avg Tenure", f"{avg_tenure:.1f} mos")

st.markdown("---")
COLORS = {"No": "#2E86AB", "Yes": "#E63946"}

# 5. Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Executive Summary",
    "💳 Contracts & Billing",
    "🧩 All 17 Categorical Features",
    "📋 Data Explorer"
])

with tab1:
    col_a, col_b = st.columns([1, 1.4])
    with col_a:
        st.subheader("Overall Churn Split")
        churn_df = fdf['Churn'].value_counts().reset_index()
        churn_df.columns = ['Churn', 'Count']
        fig_donut = px.pie(churn_df, names='Churn', values='Count', hole=0.5, color='Churn', color_discrete_map=COLORS)
        fig_donut.update_traces(textposition='inside', textinfo='percent+label+value')
        fig_donut.update_layout(height=380, margin=dict(t=20, b=20, l=20, r=20))
        st.plotly_chart(fig_donut, use_container_width=True)

    with col_b:
        st.subheader("Customer Tenure Distribution by Churn")
        fig_hist = px.histogram(fdf, x='tenure', color='Churn', nbins=36, barmode='overlay', color_discrete_map=COLORS, labels={'tenure': 'Tenure (Months)'})
        fig_hist.update_layout(height=380, margin=dict(t=20, b=20, l=20, r=20), bargap=0.08)
        st.plotly_chart(fig_hist, use_container_width=True)

    col_c, col_d = st.columns(2)
    with col_c:
        st.subheader("Senior Citizen Churn Rate (%)")
        ct = pd.crosstab(fdf['SeniorCitizenType'], fdf['Churn'], normalize='index') * 100
        fig_heat = px.imshow(ct.round(1), text_auto=True, color_continuous_scale='Blues', labels=dict(x="Churn", y="Senior Citizen", color="Percentage (%)"))
        fig_heat.update_layout(height=350, margin=dict(t=20, b=20, l=20, r=20))
        st.plotly_chart(fig_heat, use_container_width=True)

    with col_d:
        st.subheader("Monthly Charges vs. Churn")
        fig_box = px.box(fdf, x='Churn', y='MonthlyCharges', color='Churn', color_discrete_map=COLORS, points="outliers")
        fig_box.update_layout(height=350, margin=dict(t=20, b=20, l=20, r=20))
        st.plotly_chart(fig_box, use_container_width=True)

with tab2:
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Churn by Contract Type")
        fig_con = px.histogram(fdf, x='Contract', color='Churn', barmode='group', text_auto=True, color_discrete_map=COLORS)
        fig_con.update_layout(height=380)
        st.plotly_chart(fig_con, use_container_width=True)

    with c2:
        st.subheader("Churn by Internet Service")
        fig_net = px.histogram(fdf, x='InternetService', color='Churn', barmode='group', text_auto=True, color_discrete_map=COLORS)
        fig_net.update_layout(height=380)
        st.plotly_chart(fig_net, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.subheader("Churn by Payment Method")
        fig_pay = px.histogram(fdf, x='PaymentMethod', color='Churn', barmode='group', text_auto=True, color_discrete_map=COLORS)
        fig_pay.update_layout(height=400)
        st.plotly_chart(fig_pay, use_container_width=True)

    with c4:
        st.subheader("Total Charges Distribution by Churn")
        fig_tot = px.histogram(fdf, x='TotalCharges', color='Churn', nbins=40, barmode='overlay', color_discrete_map=COLORS)
        fig_tot.update_layout(height=400, bargap=0.05)
        st.plotly_chart(fig_tot, use_container_width=True)

with tab3:
    st.subheader("Interactive Matrix of Categorical Columns vs. Churn")
    cat_cols = [
        'gender', 'SeniorCitizen', 'Partner', 'Dependents',
        'PhoneService', 'MultipleLines', 'InternetService',
        'OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 'TechSupport',
        'StreamingTV', 'StreamingMovies', 'Contract', 'PaperlessBilling',
        'PaymentMethod', 'SeniorCitizenType'
    ]
    selected_cats = st.multiselect("Select columns to view:", options=cat_cols, default=cat_cols)

    for idx in range(0, len(selected_cats), 3):
        cols = st.columns(3)
        for j in range(3):
            if idx + j < len(selected_cats):
                col_name = selected_cats[idx + j]
                with cols[j]:
                    fig_cat = px.histogram(
                        fdf, x=col_name, color='Churn', barmode='group',
                        text_auto=True, color_discrete_map=COLORS,
                        title=f"<b>{col_name}</b> vs Churn"
                    )
                    fig_cat.update_layout(height=300, margin=dict(t=40, b=20, l=10, r=10), xaxis_title="", yaxis_title="Count", legend_title="Churn")
                    st.plotly_chart(fig_cat, use_container_width=True)

with tab4:
    st.subheader("Filtered Customer Dataset")
    st.dataframe(fdf, use_container_width=True, height=400)
    csv_data = fdf.to_csv(index=False).encode('utf-8')
    st.download_button(label="⬇️ Download Filtered Data as CSV", data=csv_data, file_name="filtered_customer_churn.csv", mime="text/csv")

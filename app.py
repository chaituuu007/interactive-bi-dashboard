import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Interactive BI Dashboard", page_icon="📊", layout="wide")
BASE = Path(__file__).parent / "data"
wt = pd.read_csv(BASE / "web_traffic_clean.csv", parse_dates=["Date"])
ch = pd.read_csv(BASE / "customer_churn_clean.csv")
rm = pd.read_csv(BASE / "regional_market_clean.csv")
ab = pd.read_csv(BASE / "checkout_ab_test_clean.csv", parse_dates=["Timestamp"])

st.title("Data Analytics — Interactive BI Dashboard")
st.caption("Web traffic • Customer churn • Regional market • Checkout experiment")

st.sidebar.header("Dashboard Filters")
min_date, max_date = wt["Date"].min().date(), wt["Date"].max().date()
date_range = st.sidebar.date_input("Date range", (min_date, max_date), min_value=min_date, max_value=max_date)
sel_region = st.sidebar.selectbox("Region", ["All"] + sorted(wt["Region"].dropna().unique()))
sel_source = st.sidebar.selectbox("Traffic source", ["All"] + sorted(wt["Source"].dropna().unique()))

fwt = wt.copy()
if isinstance(date_range, tuple) and len(date_range) == 2:
    fwt = fwt[(fwt["Date"].dt.date >= date_range[0]) & (fwt["Date"].dt.date <= date_range[1])]
if sel_region != "All":
    fwt = fwt[fwt["Region"] == sel_region]
if sel_source != "All":
    fwt = fwt[fwt["Source"] == sel_source]

revenue = ab.loc[ab["OrderValueINR"] > 0, "OrderValueINR"].sum()
active_users = fwt.loc[fwt["Registered"].eq("Yes"), "SessionID"].nunique()
churn_pct = ch["Churn"].eq("Yes").mean()
avg_ticket = ab.loc[ab["OrderValueINR"] > 0, "OrderValueINR"].mean()

c1,c2,c3,c4 = st.columns(4)
c1.metric("Total Revenue", f"₹{revenue:,.0f}")
c2.metric("Registered Users", f"{active_users:,}")
c3.metric("Churn Rate", f"{churn_pct:.1%}")
c4.metric("Avg Ticket Size", f"₹{avg_ticket:,.0f}")

st.divider()
a,b = st.columns(2)
with a:
    daily = fwt.groupby("Date", as_index=False).agg(Sessions=("SessionID","nunique"))
    st.plotly_chart(px.line(daily, x="Date", y="Sessions", title="Traffic Trend"), use_container_width=True)
with b:
    src = fwt.groupby("Source", as_index=False).agg(Sessions=("SessionID","nunique"))
    st.plotly_chart(px.bar(src, x="Source", y="Sessions", title="Sessions by Traffic Source"), use_container_width=True)

a,b = st.columns(2)
with a:
    reg = fwt.groupby("Region", as_index=False).agg(Sessions=("SessionID","nunique")).sort_values("Sessions", ascending=False).head(12)
    st.plotly_chart(px.bar(reg, x="Sessions", y="Region", orientation="h", title="Top Regions by Sessions"), use_container_width=True)
with b:
    cv = ch.groupby("ContractType", as_index=False).agg(Customers=("CustomerID","nunique"), Churned=("Churn", lambda s:(s=="Yes").sum()))
    cv["ChurnRate"] = cv["Churned"]/cv["Customers"]
    fig = px.bar(cv, x="ContractType", y="ChurnRate", title="Churn Rate by Contract Type")
    fig.update_yaxes(tickformat=".0%")
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Checkout A/B Test")
abv = ab.groupby("Variant", as_index=False).agg(Visitors=("VisitorID","nunique"), Conversions=("Converted", lambda s:(s=="Yes").sum()), Revenue=("OrderValueINR","sum"))
abv["ConversionRate"] = abv["Conversions"]/abv["Visitors"]
a,b = st.columns(2)
with a:
    fig=px.bar(abv,x="Variant",y="ConversionRate",text_auto=".1%",title="Conversion Rate by Variant")
    fig.update_yaxes(tickformat=".0%")
    st.plotly_chart(fig,use_container_width=True)
with b:
    st.plotly_chart(px.bar(abv,x="Variant",y="Revenue",title="Revenue by Variant"),use_container_width=True)

st.subheader("Regional Market Opportunities")
map_df = rm.dropna(subset=["Latitude","Longitude"])
fig = px.scatter_map(map_df, lat="Latitude", lon="Longitude", size="MonthlySearchDemand",
    color="LeadConversionRate", hover_name="City",
    hover_data=["State","MonthlySearchDemand","ExistingCompetitors","EstimatedAcquisitionCostINR"],
    zoom=3.8, height=500, color_continuous_scale="Viridis")
fig.update_layout(map_style="open-street-map", margin=dict(l=0,r=0,t=10,b=0))
st.plotly_chart(fig, use_container_width=True)

st.caption("Synthetic learning data. Traffic filters apply to traffic analysis; the other datasets are analyzed independently because they do not share a common transaction key.")

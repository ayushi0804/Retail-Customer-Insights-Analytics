from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "retail_orders.csv"

st.set_page_config(page_title="Retail Customer Insights", page_icon="📊", layout="wide")
st.title("Retail Customer Insights & Business Analytics")
st.caption("Portfolio demonstration using synthetic retail order data — not real company data.")

@st.cache_data
def load_data():
    data = pd.read_csv(DATA, parse_dates=["order_date"])
    data["revenue"] = pd.to_numeric(data["revenue"], errors="coerce").fillna(0)
    return data

df = load_data()
st.sidebar.header("Explore data")
brands = st.sidebar.multiselect("Brand", sorted(df.brand.unique()), default=sorted(df.brand.unique()))
categories = st.sidebar.multiselect("Category", sorted(df.category.unique()), default=sorted(df.category.unique()))
cities = st.sidebar.multiselect("City", sorted(df.city.unique()), default=sorted(df.city.unique()))
filtered = df[df.brand.isin(brands) & df.category.isin(categories) & df.city.isin(cities)]

orders = filtered.order_id.nunique()
returned = int(filtered.loc[filtered.is_returned == 1, "order_id"].nunique())
rate = returned / orders * 100 if orders else 0
revenue = filtered.revenue.sum()
aov = revenue / orders if orders else 0

c1,c2,c3,c4 = st.columns(4)
c1.metric("Orders", f"{orders:,}")
c2.metric("Revenue", f"₹{revenue:,.0f}")
c3.metric("Average order value", f"₹{aov:,.0f}")
c4.metric("Return rate", f"{rate:.1f}%")

left,right = st.columns(2)
with left:
    brand = filtered.groupby("brand", as_index=False).agg(orders=("order_id","nunique"), returned=("is_returned","sum"))
    brand["return_rate_pct"] = brand["returned"] / brand["orders"] * 100
    st.subheader("Return rate by brand")
    st.plotly_chart(px.bar(brand.sort_values("return_rate_pct",ascending=False), x="brand", y="return_rate_pct", title="Brand return rate (%)"), use_container_width=True)
with right:
    st.subheader("Orders by category")
    cat = filtered.groupby("category",as_index=False).agg(orders=("order_id","nunique"))
    st.plotly_chart(px.pie(cat,names="category",values="orders",hole=.45,title="Order mix by category"),use_container_width=True)

left,right = st.columns(2)
with left:
    st.subheader("Return reasons")
    reasons = filtered[filtered.is_returned == 1]["return_reason"].value_counts().rename_axis("reason").reset_index(name="orders")
    if not reasons.empty:
        st.plotly_chart(px.bar(reasons,x="reason",y="orders",title="Most common return reasons"),use_container_width=True)
    else:
        st.info("No returned orders in the selected filters.")
with right:
    st.subheader("Monthly return trend")
    monthly = filtered.assign(month=filtered.order_date.dt.to_period("M").astype(str)).groupby("month",as_index=False).agg(orders=("order_id","nunique"),returned=("is_returned","sum"))
    monthly["return_rate_pct"] = monthly["returned"] / monthly["orders"] * 100
    st.plotly_chart(px.line(monthly,x="month",y="return_rate_pct",markers=True,title="Monthly return rate (%)"),use_container_width=True)

st.subheader("Brand monitoring: simple threshold screen")
baseline = rate
brand["flag"] = brand["return_rate_pct"] > baseline * 1.5
st.write(f"Current filtered baseline: **{baseline:.2f}%**. A brand is flagged above **1.5× baseline**.")
st.dataframe(brand.sort_values("return_rate_pct",ascending=False),use_container_width=True,hide_index=True)

st.subheader("Data preview")
st.dataframe(filtered.head(20),use_container_width=True,hide_index=True)
st.download_button("Download filtered data as CSV", filtered.to_csv(index=False).encode("utf-8"), "filtered_retail_orders.csv", "text/csv")

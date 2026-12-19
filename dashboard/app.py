import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components

st.set_page_config(page_title="Jordan Crime Analysis 2025", layout="wide")

st.title("Jordan Crime Pattern Analysis (2025)")

df = pd.read_csv("data/processed/jordan_crimes_processed.csv")

st.sidebar.header("Filters")
cities = ["All"] + sorted(df["city"].unique().tolist())
selected_city = st.sidebar.selectbox("Governorate", cities)

categories = ["All"] + sorted(df["crime_category"].unique().tolist())
selected_cat = st.sidebar.selectbox("Crime Category", categories)

filtered = df.copy()
if selected_city != "All":
    filtered = filtered[filtered["city"] == selected_city]
if selected_cat != "All":
    filtered = filtered[filtered["crime_category"] == selected_cat]

# KPI row
col1, col2, col3 = st.columns(3)
col1.metric("Total Incidents", len(filtered))
disc_rate = (filtered["status_binary"].mean() * 100) if len(filtered) > 0 else 0
col2.metric("Discovery Rate", f"{disc_rate:.1f}%")
top_type = filtered["crime_type"].mode()[0] if len(filtered) > 0 else "-"
col3.metric("Top Crime Type", top_type)

c1, c2 = st.columns(2)
with c1:
    fig_city = px.histogram(filtered, x="city", color="crime_category", barmode="group",
                            title="Crimes by Governorate")
    st.plotly_chart(fig_city, use_container_width=True)

with c2:
    type_counts = filtered["crime_type"].value_counts().reset_index()
    type_counts.columns = ["crime_type", "count"]
    fig_type = px.bar(type_counts, x="count", y="crime_type", orientation="h",
                      title="Crime Types Distribution")
    st.plotly_chart(fig_type, use_container_width=True)

monthly = filtered.groupby(["month", "crime_category"]).size().reset_index(name="count")
fig_month = px.line(monthly, x="month", y="count", color="crime_category", markers=True,
                    title="Monthly Trend (2025)")
st.plotly_chart(fig_month, use_container_width=True)

st.subheader("DBSCAN Hotspot Map")
try:
    with open("reports/crime_hotspots_map.html", "r", encoding="utf-8") as f:
        map_html = f.read()
    components.html(map_html, height=500)
except FileNotFoundError:
    st.info("Hotspot map file not found in reports/crime_hotspots_map.html")

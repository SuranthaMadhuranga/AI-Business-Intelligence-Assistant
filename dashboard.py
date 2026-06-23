import streamlit as st
import pandas as pd
import plotly.express as px


def show_dashboard(df):

    st.header("📊 Business Intelligence Dashboard")

    df["Order Date"] = pd.to_datetime(df["Order Date"])

    total_sales = df["Sales"].sum()

    total_profit = df["Profit"].sum()

    total_orders = len(df)

    avg_discount = df["Discount"].mean() * 100

    st.subheader("📈 Executive Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("💰 Total Sales", f"${total_sales:,.0f}")

    col2.metric("📈 Total Profit", f"${total_profit:,.0f}")

    col3.metric("🛒 Orders", f"{total_orders:,}")

    col4.metric("🏷 Avg Discount", f"{avg_discount:.1f}%")

    st.divider()

    st.subheader("📈 Monthly Sales Trend")

    monthly_sales = (
        df.groupby(pd.Grouper(key="Order Date", freq="ME"))["Sales"].sum().reset_index()
    )

    fig = px.line(monthly_sales, x="Order Date", y="Sales", markers=True)
    fig.update_layout(
        height=500,
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=120, t=20, b=20),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.divider()

    st.subheader("📊 Business Breakdown")

    col1, col2 = st.columns(2)

    category_sales = df.groupby("Category")["Sales"].sum().reset_index()

    region_sales = df.groupby("Region")["Sales"].sum().reset_index()

    with col1:

        pie_fig = px.pie(category_sales, values="Sales", names="Category", hole=0.55)

        pie_fig.update_layout(
            height=400,
            margin=dict(l=20, r=20, t=60, b=60),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            title={"text": "Sales by Category", "x": 0.5, "xanchor": "center"},
            legend=dict(orientation="h", x=0.5, xanchor="center", y=-0.10),
        )

        st.plotly_chart(
            pie_fig, use_container_width=True, config={"displayModeBar": False}
        )

    with col2:

        bar_fig = px.bar(region_sales, x="Region", y="Sales")

        bar_fig.update_layout(
            height=400,
            margin=dict(l=20, r=20, t=60, b=40),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            title={"text": "Sales by Region", "x": 0.5, "xanchor": "center"},
        )

        st.plotly_chart(
            bar_fig, use_container_width=True, config={"displayModeBar": False}
        )

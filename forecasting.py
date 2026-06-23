import streamlit as st
import pandas as pd
import plotly.express as px
import joblib


def load_forecasting_css():

    with open("styles/forecasting.css") as f:

        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def show_forecasting(df):

    load_forecasting_css()

    st.header("📈 Sales Forecasting")

    # ==================================
    # Load Prophet Model
    # ==================================

    model = joblib.load("models/prophet_sales_forecast.pkl")

    # ==================================
    # Forecast Period
    # ==================================

    forecast_days = st.slider(
        "📅 Select Forecast Period (Days)",
        min_value=7,
        max_value=90,
        value=30,
    )

    # ==================================
    # Generate Future Forecast
    # ==================================

    future = model.make_future_dataframe(periods=forecast_days)

    forecast = model.predict(future)

    # ==================================
    # Future Forecast Only
    # ==================================

    future_forecast = forecast.tail(forecast_days)[["ds", "yhat"]].rename(
        columns={
            "ds": "Date",
            "yhat": "Forecasted Sales",
        }
    )

    # Prevent negative values

    future_forecast["Forecasted Sales"] = future_forecast["Forecasted Sales"].clip(
        lower=0
    )

    # ==================================
    # Business Metrics
    # ==================================

    forecast_revenue = future_forecast["Forecasted Sales"].sum()

    avg_daily_sales = forecast_revenue / forecast_days

    highest_day = future_forecast["Forecasted Sales"].max()

    lowest_day = future_forecast["Forecasted Sales"].min()

    # ==================================
    # Trend Detection
    # ==================================

    first_week_avg = (
        future_forecast["Forecasted Sales"].head(min(7, forecast_days)).mean()
    )

    last_week_avg = (
        future_forecast["Forecasted Sales"].tail(min(7, forecast_days)).mean()
    )

    if last_week_avg > first_week_avg * 1.05:

        trend = "UPWARD 📈"

    elif last_week_avg < first_week_avg * 0.95:

        trend = "DOWNWARD 📉"

    else:

        trend = "STABLE ➖"

    # ==================================
    # KPI Cards
    # ==================================

    st.subheader("📊 Sales Outlook")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Forecast Revenue", f"${forecast_revenue:,.0f}")

    col2.metric("Avg Daily Sales", f"${avg_daily_sales:,.0f}")

    col3.metric("Forecast Period", f"{forecast_days} Days")

    with col4:

        if "UPWARD" in trend:
            trend_class = "trend-up"

        elif "DOWNWARD" in trend:
            trend_class = "trend-down"

        else:
            trend_class = "trend-stable"

        st.markdown(
            f"""
                <div class="{trend_class}">
                <div class="trend-label">TREND</div>
                <div class="trend-value">{trend}</div>
                </div>
                """,
            unsafe_allow_html=True,
        )

    st.divider()

    # ==================================
    # Forecast Chart
    # ==================================

    st.subheader("📈 Future Sales Forecast")

    fig = px.line(
        future_forecast,
        x="Date",
        y="Forecasted Sales",
        title=f"Sales Forecast - Next {forecast_days} Days",
    )

    fig.update_layout(
        template="plotly_dark",
        height=500,
        title=f"Sales Forecast - Next {forecast_days} Days",
        title_x=0.42,
        xaxis_title="Future Date",
        yaxis_title="Forecasted Sales",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=50, b=20),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.divider()

    # ==================================
    # Business Insight
    # ==================================

    st.subheader("🤖 Business Insight")

    if trend == "UPWARD 📈":

        st.markdown(
            f"""
            <div class="insight-up">

            <h4>📈 Sales are expected to trend upward over the next <strong>{forecast_days} days</strong>.</h4>

            <p class="insight-metric">
            Forecast Revenue: ${forecast_revenue:,.0f}
            </p>

            <p class="insight-metric">
            Average Daily Sales: ${avg_daily_sales:,.0f}
            </p>

            <p class="insight-metric">
            Highest Forecast Day: ${highest_day:,.0f}
            </p>

            <h3>Recommended Actions</h3>

            <ul>
            <li>Increase inventory levels</li>
            <li>Focus marketing on top-performing products</li>
            <li>Prepare for higher customer demand</li>
            <li>Ensure stock availability</li>
            </ul>

            </div>
            """,
            unsafe_allow_html=True,
        )

    elif trend == "STABLE ➖":

        st.markdown(
            f"""
            <div class="insight-stable">

            <h4>➖ Sales are expected to remain stable over the next <strong>{forecast_days} days</strong>.</h4>

            <p class="insight-metric">
            Forecast Revenue: ${forecast_revenue:,.0f}
            </p>

            <p class="insight-metric">
            Average Daily Sales: ${avg_daily_sales:,.0f}
            </p>

            <p class="insight-metric">
            Highest Forecast Day: ${highest_day:,.0f}
            </p>

            <h4>Recommended Actions</h4>

            <ul>
            <li>Maintain current inventory levels</li>
            <li>Continue existing promotions</li>
            <li>Monitor demand patterns</li>
            <li>Focus on operational efficiency</li>
            </ul>

            </div>
            """,
            unsafe_allow_html=True,
        )

    else:

        st.markdown(
            f"""
            <div class="insight-down">

            <h4>📉 Sales are expected to trend downward over the next <strong>{forecast_days} days</strong>.</h4>

            <p class="insight-metric">
            Forecast Revenue: ${forecast_revenue:,.0f}
            </p>

            <p class="insight-metric">
            Average Daily Sales: ${avg_daily_sales:,.0f}
            </p>

            <p class="insight-metric">
            Lowest Forecast Day: ${lowest_day:,.0f}
            </p>

            <h3>Recommended Actions</h3>

            <ul>
            <li>Review pricing strategy</li>
            <li>Launch targeted promotions</li>
            <li>Re-engage inactive customers</li>
            <li>Analyze low-performing products and regions</li>
            <li>Optimize inventory investment</li>
            </ul>

            </div>
            """,
            unsafe_allow_html=True,
        )

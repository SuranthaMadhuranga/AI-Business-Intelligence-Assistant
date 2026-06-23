import streamlit as st
import pandas as pd
import plotly.express as px
import joblib


def load_anomaly_css():
    with open("styles/anomaly_detection.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def show_anomaly_detection(df):
    load_anomaly_css()

    st.header("🚨 Anomaly Detection")

    # ==================================
    # Load Model, Scaler & Features
    # ==================================

    model = joblib.load("models/isolation_forest_model.pkl")

    scaler = joblib.load("models/isolation_forest_scaler.pkl")

    features = joblib.load("models/anomaly_features.pkl")

    # ==================================
    # Predict Anomalies
    # ==================================

    df = df.copy()

    X = df[features]

    X_scaled = scaler.transform(X)

    df["Anomaly"] = model.predict(X_scaled)

    df["Anomaly"] = df["Anomaly"].map({1: "Normal", -1: "Anomaly"})

    anomaly_df = df[df["Anomaly"] == "Anomaly"]

    normal_df = df[df["Anomaly"] == "Normal"]

    # ==================================
    # KPI Metrics
    # ==================================

    total_transactions = len(df)

    total_anomalies = len(anomaly_df)

    anomaly_rate = (total_anomalies / total_transactions) * 100

    anomaly_sales = anomaly_df["Sales"].sum()

    anomaly_profit = anomaly_df["Profit"].sum()

    # ==================================
    # KPI Cards
    # ==================================

    st.subheader("📊 Anomaly Outlook")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Anomalies", f"{total_anomalies:,}")

    col2.metric("Anomaly Rate", f"{anomaly_rate:.2f}%")

    col3.metric("Sales Value", f"${anomaly_sales:,.0f}")

    col4.metric("Profit Impact", f"${anomaly_profit:,.0f}")

    st.divider()

    # ==================================
    # Scatter Plot
    # ==================================

    st.subheader("📈 Sales vs Profit Anomalies")

    fig = px.scatter(
        df,
        x="Sales",
        y="Profit",
        color="Anomaly",
        hover_data=[
            "Category",
            "Region",
            "Quantity",
            "Discount",
        ],
        color_discrete_map={
            "Normal": "#22C55E",
            "Anomaly": "#FF4D6D",
        },
    )

    fig.update_traces(
        marker=dict(
            size=8,
            opacity=0.85,
            line=dict(width=0),
        )
    )

    fig.update_layout(
        height=550,
        title=dict(
            text="Sales vs Profit Anomalies",
            x=0.49,
            xanchor="center",
            font=dict(size=16, color="white"),
        ),
        paper_bgcolor="#1E293B",
        plot_bgcolor="#1E293B",
        font=dict(
            color="white",
            size=14,
        ),
        margin=dict(
            l=20,
            r=20,
            t=20,
            b=20,
        ),
        legend=dict(
            orientation="h",
            y=1.03,
            x=0.82,
            bgcolor="rgba(0,0,0,0)",
        ),
    )

    fig.update_xaxes(
        title="Sales",
        showgrid=True,
        gridcolor="rgba(255,255,255,0.05)",
        zeroline=False,
    )

    fig.update_yaxes(
        title="Profit",
        showgrid=True,
        gridcolor="rgba(255,255,255,0.05)",
        zeroline=False,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": False},
    )

    st.divider()

    # ==================================
    # Region & Category Analysis
    # ==================================

    st.subheader("📊 Anomaly Breakdown")

    col1, col2 = st.columns(2)

    # --------------------------
    # Region Analysis
    # --------------------------

    with col1:

        st.markdown("#### 📍 Region Analysis")

        region_summary = (
            anomaly_df.groupby("Region")
            .size()
            .reset_index(name="Anomalies")
            .sort_values(by="Anomalies", ascending=False)
        )

        if not region_summary.empty:

            fig_region = px.bar(
                region_summary,
                x="Region",
                y="Anomalies",
                color="Anomalies",
                color_continuous_scale=[
                    "#FECACA",
                    "#F87171",
                    "#EF4444",
                    "#B91C1C",
                ],
                text="Anomalies",
            )

            fig_region.update_traces(
                textposition="outside",
                textfont_size=14,
                marker_line_width=0,
                opacity=0.95,
            )

            fig_region.update_layout(
                height=450,
                title=dict(
                    text="Anomalies by Region",
                    x=0.5,
                    xanchor="center",
                    font=dict(
                        size=18,
                        color="white",
                    ),
                ),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(
                    l=10,
                    r=10,
                    t=60,
                    b=10,
                ),
                font=dict(
                    color="white",
                    size=13,
                ),
                coloraxis_showscale=False,
            )

            fig_region.update_xaxes(
                title=None,
                showgrid=False,
                zeroline=False,
                showline=False,
            )

            fig_region.update_yaxes(
                title=None,
                showgrid=True,
                gridcolor="rgba(255,255,255,0.05)",
                zeroline=False,
                showline=False,
            )

            st.plotly_chart(
                fig_region,
                use_container_width=True,
                config={"displayModeBar": False},
            )

    # --------------------------
    # Category Analysis
    # --------------------------

    with col2:

        st.markdown("#### 📦 Category Analysis")

        category_summary = (
            anomaly_df.groupby("Category")
            .size()
            .reset_index(name="Anomalies")
            .sort_values(by="Anomalies", ascending=False)
        )

        if not category_summary.empty:

            fig_category = px.pie(
                category_summary,
                values="Anomalies",
                names="Category",
                hole=0.55,
                color="Category",
                color_discrete_sequence=[
                    "#EF4444",
                    "#F87171",
                    "#FCA5A5",
                ],
            )

            fig_category.update_traces(
                textinfo="percent+label",
                textfont_size=13,
                marker=dict(
                    line=dict(
                        color="#1E293B",
                        width=2,
                    )
                ),
            )

            fig_category.update_layout(
                height=450,
                margin=dict(
                    l=20,
                    r=20,
                    t=60,
                    b=60,
                ),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                title=dict(
                    text="Anomaly Distribution by Category",
                    x=0.5,
                    xanchor="center",
                    font=dict(
                        size=18,
                        color="white",
                    ),
                ),
                font=dict(
                    color="white",
                    size=13,
                ),
                legend=dict(
                    orientation="h",
                    x=0.5,
                    xanchor="center",
                    y=-0.10,
                ),
            )

            st.plotly_chart(
                fig_category,
                use_container_width=True,
                config={"displayModeBar": False},
            )
    st.divider()

    # ==================================
    # Detected Anomalies
    # ==================================

    st.subheader("🚨 Detected Anomalies")

    display_columns = [
        "Order Date",
        "Region",
        "Category",
        "Sales",
        "Profit",
        "Quantity",
        "Discount",
    ]

    anomaly_display = (
        anomaly_df[display_columns].sort_values(by="Sales", ascending=False).copy()
    )

    # ==================================
    # Format Data
    # ==================================

    anomaly_display["Order Date"] = pd.to_datetime(
        anomaly_display["Order Date"]
    ).dt.strftime("%Y-%m-%d")

    anomaly_display["Sales"] = anomaly_display["Sales"].map(lambda x: f"${x:,.2f}")

    anomaly_display["Profit"] = anomaly_display["Profit"].map(lambda x: f"${x:,.2f}")

    anomaly_display["Discount"] = anomaly_display["Discount"].map(lambda x: f"{x:.0%}")

    # ==================================
    # Rename Columns
    # ==================================

    anomaly_display = anomaly_display.rename(
        columns={
            "Order Date": "Date",
            "Sales": "Sales Value",
            "Profit": "Profit Impact",
            "Quantity": "Units",
            "Discount": "Discount Rate",
        }
    )

    # ==================================
    # Summary
    # ==================================

    st.info(
        f"🚨 Showing {len(anomaly_display):,} anomalous transactions detected by the Isolation Forest model."
    )

    # ==================================
    # Styled DataFrame
    # ==================================

    styled_df = anomaly_display.style.map(
        lambda value: (
            "color:#EF4444; font-weight:bold;"
            if isinstance(value, str) and "-" in value
            else ""
        ),
        subset=["Profit Impact"],
    )

    st.dataframe(
        styled_df,
        use_container_width=True,
        height=500,
        hide_index=True,
    )

    st.divider()

    # ==================================
    # Anomaly Summary
    # ==================================

    st.subheader("📋 Anomaly Summary")

    highest_sale = f"${anomaly_df['Sales'].max():,.0f}" if len(anomaly_df) > 0 else "$0"

    worst_profit = (
        f"${anomaly_df['Profit'].min():,.0f}" if len(anomaly_df) > 0 else "$0"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            f"""
            <div class="risk-sale-card">
            <div class="anomaly-label">
            LARGEST RISK TRANSACTION
            </div>
            <div class="anomaly-value">
            {highest_sale}
            </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="profit-loss-card">
            <div class="anomaly-label">
            WORST PROFIT IMPACT
            </div>
            <div class="anomaly-value">
            {worst_profit}
            </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()

    # ==================================
    # Business Insight
    # ==================================

    st.subheader("🤖 Business Insight")

    if total_anomalies > 0:

        top_region = (
            region_summary.iloc[0]["Region"] if not region_summary.empty else "N/A"
        )

        top_category = (
            category_summary.iloc[0]["Category"]
            if not category_summary.empty
            else "N/A"
        )

        st.markdown(
            f"""
            <div class="anomaly-insight">

            <h4>
            🚨 {total_anomalies} anomalous transactions detected.
            </h4>

            <p class="insight-metric">
            Sales Value: ${anomaly_sales:,.0f}
            </p>

            <p class="insight-metric">
            Profit Impact: ${anomaly_profit:,.0f}
            </p>

            <p class="insight-metric">
            Most Affected Region: {top_region}
            </p>

            <p class="insight-metric">
            Most Affected Category: {top_category}
            </p>

            <h3>Recommended Actions</h3>

            <ul>
            <li>Review high-risk transactions</li>
            <li>Investigate excessive discounts</li>
            <li>Audit loss-making orders</li>
            <li>Monitor unusual customer activity</li>
            </ul>

            </div>
            """,
            unsafe_allow_html=True,
        )

    else:

        st.markdown(
            """
            <div class="anomaly-safe">

            <h4>
            ✅ No significant anomalies detected.
            </h4>

            <p class="insight-metric">
            Business performance appears stable.
            </p>

            <p class="insight-metric">
            No unusual sales behavior was identified.
            </p>

            </div>
            """,
            unsafe_allow_html=True,
        )

import streamlit as st
import pandas as pd
import plotly.express as px
import joblib


def load_segmentation_css():
    with open("styles/segmentation.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def show_segmentation(df):
    load_segmentation_css()

    st.header("👥 Customer Segmentation")

    # =========================
    # Load Saved Models
    # =========================

    kmeans = joblib.load("models/kmeans_model.pkl")
    scaler = joblib.load("models/kmeans_scaler.pkl")
    cluster_mapping = joblib.load("models/cluster_mapping.pkl")

    # =========================
    # Create RFM Features
    # =========================

    df["Order Date"] = pd.to_datetime(df["Order Date"])

    snapshot_date = df["Order Date"].max() + pd.Timedelta(days=1)

    customer_df = (
        df.groupby("Customer ID")
        .agg(
            Recency=("Order Date", lambda x: (snapshot_date - x.max()).days),
            Frequency=("Order ID", "nunique"),
            Monetary=("Sales", "sum"),
        )
        .reset_index()
    )

    # =========================
    # Scale Features
    # =========================

    X_scaled = scaler.transform(customer_df[["Recency", "Frequency", "Monetary"]])

    # =========================
    # Predict Clusters
    # =========================

    customer_df["Cluster"] = kmeans.predict(X_scaled)

    customer_df["Segment"] = customer_df["Cluster"].map(cluster_mapping)

    # =========================
    # KPI Metrics
    # =========================

    vip = customer_df[customer_df["Segment"] == "VIP"].shape[0]

    loyal = customer_df[customer_df["Segment"] == "Loyal"].shape[0]

    regular = customer_df[customer_df["Segment"] == "Regular"].shape[0]

    at_risk = customer_df[customer_df["Segment"] == "At Risk"].shape[0]

    st.subheader("📊 Customer Outlook")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            f"""
            <div class="vip-card">
            <div class="label">👑 VIP</div>
            <div class="value">{vip}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="loyal-card">
            <div class="label">❤️ Loyal</div>
            <div class="value">{loyal}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            f"""
            <div class="regular-card">
            <div class="label">🙂 Regular</div>
            <div class="value">{regular}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col4:
        st.markdown(
            f"""
            <div class="risk-card">
            <div class="label">⚠️ At Risk</div>
            <div class="value">{at_risk}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()

    ### Segment Distribution ###

    st.subheader("👥 Customer Segmentation Overview")

    segment_counts = customer_df["Segment"].value_counts().reset_index()

    segment_counts.columns = ["Segment", "Customers"]

    segment_order = [
        "VIP",
        "Loyal",
        "Regular",
        "At Risk",
    ]

    segment_counts["Segment"] = pd.Categorical(
        segment_counts["Segment"],
        categories=segment_order,
        ordered=True,
    )

    segment_counts = segment_counts.sort_values("Segment")

    # KPI Card Colors
    color_map = {
        "VIP": "#B28E1B",
        "Loyal": "#22C55E",
        "Regular": "#60A5FA",
        "At Risk": "#EF4444",
    }

    fig = px.bar(
        segment_counts,
        y="Segment",
        x="Customers",
        color="Segment",
        text="Customers",
        orientation="h",
        color_discrete_map=color_map,
    )

    fig.update_traces(
        textposition="outside",
        marker_line_width=0,
        hovertemplate="<b>%{y}</b><br>" + "Customers: %{x}<extra></extra>",
    )

    fig.update_layout(
        title={
            "text": "Customer Segment Distribution",
            "x": 0.5,
            "xanchor": "center",
        },
        template="plotly_dark",
        height=500,
        showlegend=False,
        margin=dict(
            l=30,
            r=30,
            t=70,
            b=30,
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis_title="Customers",
        yaxis_title="",
        hoverlabel=dict(
            bgcolor="#1A2438",
            font_size=14,
            font_family="Segoe UI",
        ),
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="rgba(255,255,255,0.08)",
        zeroline=False,
    )

    fig.update_yaxes(
        showgrid=False,
    )

    left, center, right = st.columns([0.2, 9.6, 0.2])

    with center:
        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False},
        )

    st.divider()

    # Top 10 At Risk Customers

    st.subheader("🚨 Top 10 At Risk Customers")

    at_risk_customers = (
        customer_df[customer_df["Segment"] == "At Risk"]
        .sort_values("Recency", ascending=False)
        .head(10)
    )

    at_risk_display = at_risk_customers[
        ["Customer ID", "Recency", "Frequency", "Monetary"]
    ].rename(
        columns={
            "Recency": "Inactive Days",
            "Frequency": "Total Orders",
            "Monetary": "Total Revenue ($)",
        }
    )

    st.table(at_risk_display.reset_index(drop=True))

    st.divider()

    # Top 10 Customers

    st.subheader("🏆 Top 10 Customers")

    top_customers = customer_df.sort_values("Monetary", ascending=False).head(10)

    top_customers_display = top_customers[
        ["Customer ID", "Recency", "Frequency", "Monetary", "Segment"]
    ].rename(
        columns={
            "Recency": "Inactive Days",
            "Frequency": "Total Orders",
            "Monetary": "Total Revenue ($)",
            "Segment": "Customer Type",
        }
    )

    st.table(top_customers_display.reset_index(drop=True))

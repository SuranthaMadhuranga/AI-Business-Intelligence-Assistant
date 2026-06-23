import streamlit as st
import pandas as pd

from dashboard import show_dashboard
from segmentation import show_segmentation
from forecasting import show_forecasting
from anomaly_detection import show_anomaly_detection

from business_advisor import show_business_advisor

st.set_page_config(page_title="AI Business Intelligence Assistant", layout="wide")


def load_css():
    with open("styles/global.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


load_css()


st.markdown(
    """
    <h1 style='
    text-align: center;
    color: white;
    font-size: 3rem;
    font-weight: 700;
    margin-bottom: 20px;
    '>
    🚀 AI Business Intelligence Assistant
    </h1>
    """,
    unsafe_allow_html=True,
)

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "📊 Dashboard",
            "👥 Customers",
            "📈 Forecasting",
            "⚠️ Anomaly Detection",
            "💬 Business Advisor",
        ]
    )

    with tab1:
        show_dashboard(df)

    with tab2:
        show_segmentation(df)

    with tab3:
        show_forecasting(df)

    with tab4:
        show_anomaly_detection(df)

    with tab5:
        show_business_advisor(df)

else:

    st.info("📁 Upload a CSV file to start the analysis.")

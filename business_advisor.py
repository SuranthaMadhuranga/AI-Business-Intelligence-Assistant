import streamlit as st

from ai_summary import show_ai_summary
from gemini_chat import show_ai_chat


def show_business_advisor(df):

    st.header("💬 Business Advisor")

    show_ai_summary(df)

    st.divider()

    show_ai_chat(df)

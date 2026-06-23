import streamlit as st
from gemini_client import model


def show_ai_chat(df):

    # ==========================
    # CSS
    # ==========================

    st.markdown(
        """
        <style>

        /* =========================================
        TITLE
        ========================================= */

        .advisor-title{
            font-size:38px;
            font-weight:700;
            color:white;
            margin-bottom:20px;
        }

        /* =========================================
        INPUT LABEL
        ========================================= */

        div[data-testid="stTextInput"] label {

            font-size: 18px !important;
            font-weight: 600 !important;
            color: white !important;
        }

        /* =========================================
        INPUT BOX
        ========================================= */

        .stTextInput input{
            font-size:16px !important;
            font-weight:500;
            padding:14px 18px !important;
            border-radius:12px !important;
        }

        /* =========================================
        RESPONSE CARD
        ========================================= */

        .ai-card {

            background: #1A2438;
            border: 1px solid #3F5D87;
            border-radius: 18px;
            padding: 35px;
            margin-top: 20px;
            color: #FFFFFF;
            font-size: 22px;
            line-height: 1.9;
            box-shadow:
            0 8px 24px rgba(0,0,0,0.25);
        }

        /* =========================================
        MOBILE
        ========================================= */

        @media (max-width:768px){

            .ai-card{
                font-size:18px;
                padding:25px;
            }

            .stTextInput input{
                font-size:18px !important;
            }
        }

        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="advisor-title">
        💬 AI Business Advisor
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div style="
        font-size:18px;
        font-weight:600;
        color:white;
        margin-bottom:8px;
        ">
        Ask about your business:
        </div>
        """,
        unsafe_allow_html=True,
    )

    question = st.text_input(
        "",
        label_visibility="collapsed",
    )

    if question:
        question_lower = question.lower()

        # ==========================
        # Customer Context
        # ==========================

        customer_context = f"""
        Total Customers:
            {df['Customer ID'].nunique()}

            Top Customers By Sales:

                {
                    df.groupby('Customer Name')['Sales']
                    .sum()
                    .sort_values(ascending=False)
                    .head(3)
                    .to_string()
                }
                """
        # ==========================
        # Product Context
        # ==========================

        product_context = f"""
        Product Category Performance:

            {
                df.groupby('Category')['Sales']
                .sum()
                .sort_values(ascending=False)
                .to_string()
            }
            """
        # ==========================
        # Region Context
        # ==========================

        region_context = f"""
        Regional Sales Performance:

            {
                df.groupby('Region')['Sales']
                .sum()
                .sort_values(ascending=False)
                .to_string()
            }
        
            """
        # ==========================
        # Sales Context
        # ==========================

        sales_context = f"""
        Total Sales:
            ${df['Sales'].sum():,.2f}

        Total Profit:
            ${df['Profit'].sum():,.2f}

        Total Orders:
            {len(df)}

        Total Customers:
            {df['Customer ID'].nunique()}
        """
        # ==========================
        # Context Selection
        # ==========================

        if any(
            word in question_lower
            for word in [
                "customer",
                "customers",
                "buyer",
                "client",
                "segment",
            ]
        ):

            context = customer_context

        elif any(
            word in question_lower
            for word in [
                "product",
                "category",
                "item",
            ]
        ):

            context = product_context

        elif any(
            word in question_lower
            for word in [
                "region",
                "area",
                "location",
            ]
        ):

            context = region_context

        else:

            context = sales_context

        # ==========================
        # Gemini Prompt
        # ==========================

        prompt = f"""
        You are a Senior Business Intelligence Consultant.

        Business Context:

            {context}

        User Question:

            {question}

        Instructions:

            - Use the provided business data as the primary source of information.
            - Answer the user's question in a professional business consulting style.
            - Keep the answer between 80 and 120 words.
            - Explain the business insight clearly and naturally.
            - Provide one actionable management recommendation.
            - Use plain text only.
            - Use 2 short paragraphs.
            - Do not use headings.
            - Do not use bullet points.
            - Do not mention limitations, missing information, or unavailable data.
            - Focus on practical business value and decision-making.
            - Be concise but informative.
       
        """

        with st.spinner("Analyzing business data..."):

            try:

                response = model.generate_content(prompt)

                st.markdown(
                    f"""
                    <div class="ai-card">
                    {response.text.replace(chr(10), "<br>")}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            except Exception:

                st.warning(
                    "⚠️ AI service is temporarily unavailable. Please try again later."
                )

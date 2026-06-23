import streamlit as st


def show_ai_summary(df):

    # ==========================
    # Business Metrics
    # ==========================

    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = len(df)
    total_customers = df["Customer ID"].nunique()

    avg_order_value = total_sales / total_orders

    profit_margin = (total_profit / total_sales) * 100 if total_sales > 0 else 0

    # ==========================
    # Top Region
    # ==========================

    region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

    top_region = region_sales.index[0]
    top_region_sales = region_sales.iloc[0]

    # ==========================
    # Top Category
    # ==========================

    category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

    top_category = category_sales.index[0]
    top_category_sales = category_sales.iloc[0]

    # ==========================
    # Top Customer
    # ==========================

    customer_sales = (
        df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False)
    )

    top_customer = customer_sales.index[0]
    top_customer_sales = customer_sales.iloc[0]

    # ==========================
    # CSS
    # ==========================

    st.markdown(
        """
        <style>

        .summary-card{
            background:#1A2438;
                border:1px solid #324766;
                border-radius:18px;
                padding:30px;
                margin-top:15px;
                font-size:18px;
                line-height:1.9;
            }

            .summary-card h3{
                font-size:28px;
                margin-top:20px;
                margin-bottom:15px;
            }

            .summary-card ul{
                font-size:18px;
            }

            .highlight{
                color:#4ADE80;
                    font-weight:700;
                }

                </style>
                """,
        unsafe_allow_html=True,
    )

    # ==========================
    # Executive Summary
    # ==========================

    st.subheader("📋 Executive Summary")

    st.markdown(
        f"""
        <div class="summary-card">

        <h3>📊 Business Performance</h3>

        <ul>
        <li><b>Total Sales:</b> <span class="highlight">${total_sales:,.2f}</span></li>
        <li><b>Total Profit:</b> <span class="highlight">${total_profit:,.2f}</span></li>
        <li><b>Profit Margin:</b> <span class="highlight">{profit_margin:.2f}%</span></li>
        <li><b>Total Orders:</b> <span class="highlight">{total_orders:,}</span></li>
        <li><b>Total Customers:</b> <span class="highlight">{total_customers:,}</span></li>
        <li><b>Average Order Value:</b> <span class="highlight">${avg_order_value:,.2f}</span></li>
        </ul>

        <hr>

        <h3>🌍 Regional Performance</h3>

        <ul>
        <li><b>Top Performing Region:</b> <span class="highlight">{top_region}</span></li>
        <li><b>Regional Sales:</b> <span class="highlight">${top_region_sales:,.2f}</span></li>
        </ul>

        <hr>

        <h3>🛍 Product Performance</h3>

        <ul>
        <li><b>Best Selling Category:</b> <span class="highlight">{top_category}</span></li>
        <li><b>Category Sales:</b> <span class="highlight">${top_category_sales:,.2f}</span></li>
        </ul>

        <hr>

        <h3>👑 Customer Insights</h3>

        <ul>
        <li><b>Top Customer:</b> <span class="highlight">{top_customer}</span></li>
        <li><b>Revenue Contribution:</b> <span class="highlight">${top_customer_sales:,.2f}</span></li>
        </ul>

        <hr>

        <h3>💡 Key Insights</h3>

        <ul>
        <li><b>{top_region}</b> remains the strongest revenue-generating region.</li>

        <li><b>{top_category}</b> is the leading product category and contributes the highest sales volume.</li>

        <li>The business maintains a healthy <b>{profit_margin:.2f}% profit margin</b>.</li>

        <li>Revenue is supported by <b>{total_customers:,} active customers</b>.</li>

        <li>The current average order value is <b>${avg_order_value:,.2f}</b>.</li>
        </ul>

        <hr>

        <h3>🚀 Management Recommendations</h3>

        <ul>
        <li>Focus marketing campaigns on underperforming regions.</li>

        <li>Continue investing in <b>{top_category}</b> products.</li>

        <li>Strengthen customer retention and loyalty initiatives.</li>

        <li>Monitor operational costs to improve profitability.</li>

        <li>Increase upselling and cross-selling opportunities to raise average order value.</li>
        </ul>

        </div>
        """,
        unsafe_allow_html=True,
    )

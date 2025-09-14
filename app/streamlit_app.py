import streamlit as st
import numpy as np 
import pandas as pd 
import altair as alt
import time
import random

st.sidebar.title("BizLens Menu")
menu_sidebar = st.sidebar.radio('Go to', ('Dashboard', 'Inventory', 'Ledger', 'Insights', 'Settings'))

if menu_sidebar == "Dashboard":
    st.markdown(
    """
    <div style="text-align: center;">
        <img src="https://www.shutterstock.com/image-vector/baby-dummy-teat-isolated-vector-260nw-2658399109.jpg" alt="BizLens Icon" style="border-radius: 15%, width="200" height="200";">
        <h1>  Your Business Name</h1>
        <p style="font-size:18px; color:gray;">Bizlens</p>
        <p style="front-soze:14px; color:grayl">Your numbers, Our Intelligence</p>
    </div>
    """, unsafe_allow_html= True
    )

    
    sales_data = pd.DataFrame({
        "Day": [f"Day {i}" for i in range(1, 8)],
        "Sales": np.random.randint(2000, 5000, size=7)
})

    df = pd.DataFrame(sales_data)

    bar = (
        alt.Chart(df).mark_bar(color="#4CAF50")
    .encode(x="Day", y="Sales", tooltip=["Day", "Sales"])
    .properties(height=300)
                )
    
    line = alt.Chart(df).mark_line(color='orange', point = True).encode(x = 'Day', y = 'Sales')
    
    combo_chart = (bar+line).properties(height = 350)
    st.altair_chart(combo_chart, use_container_width=True)

    st.subheader("💸 Expense Breakdown")

    expense_data = pd.DataFrame({
    "Category": ["Rent", "Salaries", "Marketing", "Utilities", "Misc"],
    "Amount": np.random.randint(2000, 5000, size=5)
    })

    pie_chart = (
    alt.Chart(expense_data)
    .mark_arc(innerRadius=50)
    .encode(theta="Amount", color="Category", tooltip=["Category", "Amount"])
                )
    st.altair_chart(pie_chart, use_container_width=True)

    st.subheader("Profit Card")
    weekly_sales = df["Sales"].sum()
    weekly_expenses = expense_data["Amount"].sum()
    weekly_cogs = np.random.randint(25000,35000)
    weekly_profit = weekly_sales - weekly_expenses - weekly_cogs 

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Sales revenue", f"₹{weekly_sales}")
    col2.metric("Expenses", f"₹{weekly_expenses}")
    col3.metric("Cost of goods sold", f"₹{weekly_cogs}")
    col4.metric("Profit", f"₹{weekly_profit}")

    st.subheader("📊 Dashboard AI Insights")
    insights = [
        "📉 Your sales this week (₹42,000) are 12% lower than last week. Dairy showed the sharpest decline.",
        "📈 Monthly Sales are trending upward, but remain 8% below the 6-month average.",
        "⚡ Daily sales show volatility: mid-week spikes but weak weekends.",
        "💸 Expenses are rising steadily while sales stay flat, possible inefficiency.",
        "💹 Profit margins remained steady despite a dip in sales last month.",
        "🗓️ Sales spike at month-end, likely due to salary cycles. Consider offers here."
    ]
    for insight in insights:
        st.success(insight)


if menu_sidebar == "Inventory":
    st.header("📦 Inventory Management")

    data = {
    "Product": ["Milk", "Rice", "Soap", "Apples", "Shampoo"],
    "Category": ["Dairy", "Grocery", "Household", "Fruits", "Personal Care"],
    "Stock": [5, 50, 8, 20, 3],
    "Weekly Sales": [15, 30, 5, 25, 2],  
    "Cost Price": [35, 1200, 25, 80, 90],
    "Selling Price": [45, 1500, 30, 100, 120],
    "Last Restock": ["2025-08-10", "2025-08-01", "2025-08-15", "2025-08-18", "2025-08-12"]
    }

    df = pd.DataFrame(data)
    df["Profit per Unit"] = df["Selling Price"] - df["Cost Price"]

    st.dataframe(df)

    st.subheader("🤖 Smart Inventory Insights")

    for i, row in df.iterrows():
        if row["Stock"] < 10:
            st.warning(f"⚠️ {row['Product']} is low on stock ({row['Stock']} left). Restock soon!")

    fast_movers = df.sort_values("Weekly Sales", ascending=False).head(2)
    slow_movers = df.sort_values("Weekly Sales").head(2)

    st.info(f"🚀 Fast Movers: {', '.join(fast_movers['Product'])} are selling the fastest.")
    st.info(f"🐢 Slow Movers: {', '.join(slow_movers['Product'])} have the lowest turnover.")

    top_margin = df.sort_values("Profit per Unit", ascending=False).iloc[0]
    st.success(f"💰 Highest Margin Product: {top_margin['Product']} "
           f"with ₹{top_margin['Profit per Unit']} profit per unit.")

    st.subheader("📊 Stock by Category")
    st.bar_chart(df.groupby("Category")["Stock"].sum())

    st.subheader("📈 Sales Velocity (Weekly)")
    scatter = alt.Chart(df).mark_circle(size=200).encode(
    x="Weekly Sales",
    y="Profit per Unit",
    size="Stock",
    color="Category",
    tooltip=["Product", "Weekly Sales", "Profit per Unit", "Stock"]
    )

    st.altair_chart(scatter, use_container_width=True)

if menu_sidebar == "Ledger":
    st.title("Ledger")
    st.subheader("🎙 Voice Entry")

    if st.button("Start Recording"):
        st.info("Listening... 🎤 (simulated)")
        transcript = "Bought 2 kg rice for 500 rupees"
        st.success(f"You said: {transcript}")

        new_entry = {
        "Date": "2025-08-29",
        "Description": "2 kg rice",
        "Category": "Groceries",
        "Cost": 500,
        "Type": "Debit"
        }

        st.write("Parsed Entry:")
        st.json(new_entry)
        st.success("✅ Added to Ledger")

    st.subheader('💳 Ledger')
    sales_data = {
    "Date" : pd.date_range("2025-01-01", periods = 10),
    "Description" : [f"Transaction {i}" for i in range(1,11)],
    "Amount (₹)" : np.random.randint(200, 2000, size = 10),
    "Type" : np.random.choice(["Sale", "Expense"], size = 10),
    }

    df = pd.DataFrame(sales_data)
    st.dataframe(df, use_container_width= True)


if menu_sidebar == "Settings":
    st.title("Settings")

if menu_sidebar == "Insights":
    st.title("Insights")
    st.title("🤖 AI-Powered Business Insights")

    st.write("Click below to let BizLens analyze your data and uncover deep insights.")

    if st.button("🔍 Generate AI Insights"):
        with st.spinner("Analyzing data with AI models..."):
            time.sleep(2)  # simulate processing
    
        st.success("✨ Insights Generated!")
    
        detailed_insights = [
        """📊 **Revenue Concentration Insight**
    Your top 20% of customers contribute **~65% of your total revenue**.  
    🧠 This indicates a strong dependence on a small customer base.  
    ✅ Recommendation: Introduce a loyalty program or referral scheme to retain these high-value customers while expanding outreach to diversify revenue streams.""",
        
        """📉 **Expense Overrun in Logistics**
    Logistics expenses have increased by **22% month-on-month**, while sales only grew by 8%.  
    🧠 This suggests operational inefficiency.  
    ✅ Recommendation: Negotiate bulk deals with courier partners or consider region-based warehouses to reduce transport costs.""",
        
        """📈 **Weekly Sales Pattern**
    AI detected consistent sales spikes on **Fridays (27% higher than weekdays)** and dips on Mondays.  
    🧠 Customers are more active toward weekends, likely linked to payday cycles.  
    ✅ Recommendation: Schedule targeted ads or promotions every Thursday evening to maximize conversions.""",
        
        """📦 **Inventory Risk Detection**
    Nearly **30% of products in Category B haven’t sold in the last 60 days**.  
    🧠 This ties up working capital and storage costs.  
    ✅ Recommendation: Bundle slow movers with fast-moving items or offer discount clearance campaigns.""",
        
        """🔮 **Predictive Profit Forecast**
    If current trends continue, **projected profit for next quarter may decline by 12%** due to rising raw material costs.  
    🧠 This forecast assumes expense growth outpacing sales growth.  
    ✅ Recommendation: Explore alternative suppliers or adjust pricing strategy early to safeguard margins.""",
        
        """🎯 **Cross-Selling Opportunity**
    Customers who purchased **Product X** had a **45% probability of buying Product Y within 7 days**.  
    🧠 This is a strong correlation between the two items.  
    ✅ Recommendation: Create combo offers or in-store prompts recommending Y alongside X.""",
    ]
    
        for i in random.sample(detailed_insights, 3):  # show 3 detailed insights each run
            st.markdown(i)
            st.markdown("---")

st.sidebar.markdown("---")
st.sidebar.markdown("**Quick Actions**")
st.sidebar.button("🔄 Refresh Data")
st.sidebar.button("🎤 Voice Entry")
st.sidebar.button("📊 Weekly Insights")
st.sidebar.button("🔔 Notifications")
st.sidebar.markdown("---")

st.sidebar.selectbox('Language', ('English', 'Hindi'), index = 0)

st.sidebar.subheader("System Status")
st.sidebar.markdown("Database: ✅ Connected") 
st.sidebar.markdown("Stock API: ⚠️ Not Synced")


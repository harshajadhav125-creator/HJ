import streamlit as st
import pandas as pd
import plotly.express as px

# Title and description
st.set_page_config(page_title="Low-Risk Investment Portfolio (Age 45–65)", layout="wide")
st.title("💰 Low-Risk Investment Portfolio (Age 45–65)")
st.markdown("""
This dashboard provides insights into **15 low-risk investment asset classes** suitable for individuals aged **45–65**. 
All asset classes are **legal in India** and are based on verified financial sources like Policybazaar, ET Money, Axis Bank, and PNB MetLife.
""")

# Data

data = {
    "Asset Class": [
        "Bank Fixed Deposits (FDs) / Post Office FDs",
        "Recurring Deposits (RDs)",
        "Public Provident Fund (PPF)",
        "Senior Citizen Savings Scheme (SCSS)",
        "National Savings Certificate (NSC)",
        "Post Office Monthly Income Scheme (POMIS)",
        "Government Bonds / G-Sec / Sovereign Bonds",
        "RBI Floating Rate Savings Bonds",
        "Tax-Free / Infrastructure Bonds (Government / PSUs)",
        "Debt Mutual Funds (Short / Medium Duration)",
        "Liquid / Ultra-Short / Money Market Funds",
        "Sovereign Gold Bonds (SGBs) / Gold ETFs",
        "Real Estate Investment Trusts (REITs) / InvITs",
        "National Pension System (NPS – Conservative / Bond Portion)",
        "Annuity / Pension or Guaranteed Return Insurance Plans"
    ],
    "Risk": [
        "Very Low", "Very Low", "Very Low", "Very Low", "Very Low", "Very Low",
        "Very Low", "Very Low", "Low", "Low", "Very Low",
        "Low to Moderate", "Low to Moderate", "Low to Moderate", "Very Low to Low"
    ],
    "Reward (Annual Return)": [
        "5.5% – 7.0%", "5.5% – 7.0%", "7.0% – 7.5%", "8.2%", "7.0% – 7.7%", "7.4%",
        "6% – 8%", "Floating (Govt-linked)", "7% – 8% (tax-free)", "6% – 7.5%", "3% – 5%",
        "Gold price + 2.5%", "7% – 9%", "7% – 9%", "5% – 8%"
    ],
    "Time for Investment": [
        "1 – 5 years", "1 – 5 years", "15 years", "5 years (extendable by 3)", "5 years", "5 years",
        "5 – 20+ years", "7 years", "10 – 15 years", "3 – 7 years", "0 – 1 year",
        "5 – 8 years", "5 – 10 years", "Up to retirement", "Lifetime / Long term"
    ],
    "Investment Percentage": [10, 5, 10, 8, 6, 5, 10, 5, 5, 8, 5, 5, 4, 4, 5],
    "Justification": [
        "Stable, insured up to ₹5 lakh via DICGC.",
        "Safe monthly saving discipline.",
        "Government-backed, tax-free returns.",
        "High return, quarterly payout (for 60+).",
        "80C eligible, secure returns.",
        "Monthly income, stable returns.",
        "Safest sovereign-backed option.",
        "Shields from interest rate shifts.",
        "Tax-free, low default risk.",
        "Professional management, good liquidity.",
        "Better than savings accounts for idle funds.",
        "Inflation hedge + interest.",
        "Real estate exposure without property management.",
        "Mix of safe bonds for retirement.",
        "Guaranteed lifetime income, capital protection."
    ]
}

df = pd.DataFrame(data)

# Display dataframe
st.dataframe(df, use_container_width=True)

# Pie chart for allocation
fig = px.pie(df, names='Asset Class', values='Investment Percentage', title='Investment Allocation by Asset Class', hole=0.4)
fig.update_traces(textinfo='percent+label')
st.plotly_chart(fig, use_container_width=True)

# Bar chart for reward comparison
fig2 = px.bar(df, x='Asset Class', y='Investment Percentage', color='Risk', title='Investment Percentage by Asset Class', text='Investment Percentage')
fig2.update_traces(textposition='outside')
fig2.update_layout(xaxis_tickangle=-45)
st.plotly_chart(fig2, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("Developed by [Your Name] | Data Source: Policybazaar, ET Money, PNB MetLife, Axis Bank, WintWealth, The Economic Times")

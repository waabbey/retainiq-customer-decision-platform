
import streamlit as st
import pandas as pd
import joblib
import os

# ----------------------------------
# 1. PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="RetainIQ | Customer Intelligence",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

# ----------------------------------
# 2. LOAD DATA
# ----------------------------------

@st.cache_data
def load_csv(filename):
    return pd.read_csv(os.path.join(DATA_DIR, filename))

@st.cache_resource
def load_decisions():
    return joblib.load(
        os.path.join(DATA_DIR, "final_decisions.pkl")
    )

executive_report = load_csv("executive_report.csv")
decision_summary = load_csv("decision_summary.csv")
evidence_decisions = load_csv("evidence_decisions.csv")
profitability = load_csv("profitability.csv")
scenario_analysis = load_csv("scenario_analysis.csv")
break_even_analysis = load_csv("break_even_analysis.csv")
final_decisions = load_decisions()

# ----------------------------------
# 3. HEADER
# ----------------------------------


# ----------------------------------
# SIDEBAR NAVIGATION
# ----------------------------------

st.sidebar.title("RetainIQ")
st.sidebar.caption("Customer Intelligence Platform")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Executive Overview",
        "Customer Intelligence",
        "Campaign Decisioning",
        "Experimental Evidence",
        "Financial Analysis"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Powered by Data Science")


st.title("RetainIQ")
st.subheader("Intelligent Customer Retention & Decision Platform")

st.write(
    "Understand customer behaviour, evaluate campaign opportunities, "
    "and make evidence-informed marketing decisions."
)



# ----------------------------------
# RETAINIQ VISUAL THEME
# ----------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F5F7FB;
}

[data-testid="stSidebar"] {
    background-color: #101D35;
}

[data-testid="stSidebar"] * {
    color: white;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1 {
    color: #14243E;
    font-weight: 800;
}

h2, h3 {
    color: #1D3557;
    font-weight: 700;
}

[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #E5EAF2;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(20,36,62,0.04);
}

[data-testid="stMetricValue"] {
    color: #087F8C;
    font-weight: 800;
}

.stButton > button {
    background-color: #087F8C;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 0.6rem 1.2rem;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #066570;
    color: white;
}

hr {
    border-color: #E2E8F0;
}

</style>
""", unsafe_allow_html=True)



st.divider()

# ----------------------------------

if page == "Executive Overview":
    # 4. EXECUTIVE OVERVIEW
    # ----------------------------------

    st.header("Executive Overview")

    total_customers = int(executive_report["Total_Customers"].sum())
    pilot_customers = int(executive_report["Pilot_Customers"].sum())
    review_customers = int(executive_report["Customers_To_Review"].sum())
    excluded_customers = int(executive_report["Customers_Not_Targeted"].sum())

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Customers Analysed", f"{total_customers:,}")
    col2.metric("Pilot Candidates", f"{pilot_customers:,}")
    col3.metric("Customers to Review", f"{review_customers:,}")
    col4.metric("Not Prioritised", f"{excluded_customers:,}")

    st.divider()

    # ----------------------------------
    # 5. CAMPAIGN COMPARISON
    # ----------------------------------

    st.header("Campaign Decision Summary")

    st.dataframe(
        executive_report,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Customer Decision Distribution")

    decision_chart = executive_report.melt(
        id_vars="Campaign",
        value_vars=[
            "Pilot_Customers",
            "Customers_To_Review",
            "Customers_Not_Targeted"
        ],
        var_name="Decision",
        value_name="Customers"
    )

    decision_chart["Decision"] = decision_chart["Decision"].map({
        "Pilot_Customers": "Controlled Pilot",
        "Customers_To_Review": "Review",
        "Customers_Not_Targeted": "Do Not Target"
    })

    st.bar_chart(
        decision_chart,
        x="Campaign",
        y="Customers",
        color="Decision",
        stack=True
    )

    st.caption(
        "Pilot candidates are recommendations for controlled testing, "
        "not approval for a full campaign rollout."
    )

    st.divider()

    # ----------------------------------

if page == "Customer Intelligence":
    # 6. CUSTOMER INTELLIGENCE
    # ----------------------------------

    st.header("Customer Intelligence")

    st.write(
        "Search for an individual customer to understand "
        "their campaign recommendation."
    )

    selected_campaign = st.selectbox(
        "Select Campaign",
        list(final_decisions.keys()),
        key="customer_campaign"
    )

    customer_data = final_decisions[selected_campaign]

    customer_index = st.number_input(
        "Enter Customer Index",
        min_value=int(customer_data["Customer_Index"].min()),
        max_value=int(customer_data["Customer_Index"].max()),
        step=1,
        key="customer_index"
    )

    if st.button("Get Customer Recommendation"):

        customer = customer_data[
            customer_data["Customer_Index"] == customer_index
        ]

        if customer.empty:
            st.warning("Customer not found.")

        else:
            customer = customer.iloc[0]

            st.subheader("Customer Recommendation")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Final Decision",
                customer["Final_Decision"]
            )

            col2.metric(
                "Conversion Uplift",
                f'{customer["Predicted_Uplift"]:.4f}'
            )

            col3.metric(
                "Spend Uplift",
                f'{customer["Predicted_Spend_Uplift"]:.4f}'
            )

            st.write("**Evidence Status:**", customer["Evidence_Status"])
            st.info(customer["Business_Explanation"])

    st.divider()

    # ----------------------------------

if page == "Campaign Decisioning":
    # 7. CAMPAIGN DECISIONING
    # ----------------------------------

    st.header("Campaign Decisioning")

    decision_campaign = st.selectbox(
        "Choose Campaign",
        list(final_decisions.keys()),
        key="decision_campaign"
    )

    decision_data = final_decisions[decision_campaign]

    selected_decision = st.selectbox(
        "Filter by Final Decision",
        [
            "All Decisions",
            "Prioritise for Controlled Pilot",
            "Review",
            "Do Not Target"
        ],
        key="decision_filter"
    )

    if selected_decision == "All Decisions":
        filtered_data = decision_data
    else:
        filtered_data = decision_data[
            decision_data["Final_Decision"] == selected_decision
        ]

    st.metric("Customers in Selected Group", f"{len(filtered_data):,}")

    st.dataframe(
        filtered_data[
            [
                "Customer_Index",
                "Predicted_Uplift",
                "Predicted_Spend_Uplift",
                "Final_Decision",
                "Evidence_Status",
                "Business_Explanation"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ----------------------------------

if page == "Experimental Evidence":
    # 8. EXPERIMENTAL EVIDENCE
    # ----------------------------------

    st.header("Experimental Evidence Analysis")

    st.write(
        "Review the experimental evidence supporting "
        "RetainIQ's campaign recommendations."
    )

    st.dataframe(
        evidence_decisions,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Evidence is evaluated at campaign and recommendation-group level. "
        "It does not establish individual customer treatment effects."
    )

    st.divider()

    # ----------------------------------

if page == "Financial Analysis":
    # 9. FINANCIAL ANALYSIS
    # ----------------------------------

    st.header("Financial Analysis")

    st.warning(
        "Financial results are model-based projections, not verified business "
        "returns. The assumed email delivery cost is $0.01 per customer. "
        "Other business costs are excluded."
    )

    total_revenue = profitability["Estimated_Incremental_Revenue"].sum()
    total_profit = profitability["Estimated_Incremental_Profit"].sum()
    total_cost = profitability["Campaign_Cost"].sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Projected Incremental Revenue", f"${total_revenue:,.2f}")
    col2.metric("Projected Incremental Profit", f"${total_profit:,.2f}")
    col3.metric("Estimated Campaign Cost", f"${total_cost:,.2f}")

    st.subheader("Campaign Profitability")

    st.dataframe(
        profitability,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Campaign Profit Comparison")

    profit_chart = profitability[
        ["Campaign", "Estimated_Incremental_Profit"]
    ].set_index("Campaign")

    st.bar_chart(profit_chart)

    st.subheader("Cost Scenario Analysis")

    st.write(
        "Explore how estimated campaign profit changes "
        "at different email delivery costs."
    )

    scenario_analysis = scenario_analysis.sort_values("Cost_Per_Email")

    st.line_chart(
        scenario_analysis,
        x="Cost_Per_Email",
        y="Estimated_Profit",
        color="Campaign"
    )

    st.dataframe(
        scenario_analysis,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Break-Even Analysis")

    st.write(
        "The break-even email cost represents the estimated maximum "
        "delivery cost per customer before projected profit reaches zero."
    )

    st.dataframe(
        break_even_analysis,
        use_container_width=True,
        hide_index=True
    )

    # ----------------------------------
# 10. FOOTER
# ----------------------------------

st.divider()

st.caption(
    "RetainIQ | Customer Intelligence & Decision Platform | "
    "Research prototype using the Hillstrom email experiment."
)

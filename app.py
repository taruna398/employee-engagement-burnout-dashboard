import streamlit as st
import plotly.express as px
from data_processing import load_and_process

st.set_page_config(page_title="Employee Engagement Dashboard", layout="wide")

df = load_and_process("Palo_Alto_Networks.csv")

# ================= SIDEBAR FILTERS =================
st.sidebar.header("Filters")

dept = st.sidebar.multiselect(
    "Department", options=sorted(df["Department"].unique()),
    default=list(df["Department"].unique())
)

role = st.sidebar.multiselect(
    "Job Role", options=sorted(df["JobRole"].unique()),
    default=list(df["JobRole"].unique())
)

overtime = st.sidebar.selectbox("Overtime", options=["All", "Yes", "No"])

engagement_min = st.sidebar.slider("Minimum Engagement Index", 0, 100, 0)

tenure_range = st.sidebar.slider(
    "Years at Company",
    int(df["YearsAtCompany"].min()), int(df["YearsAtCompany"].max()),
    (0, int(df["YearsAtCompany"].max()))
)

# Apply all filters
filtered = df[
    df["Department"].isin(dept)
    & df["JobRole"].isin(role)
    & (df["EngagementIndex"] >= engagement_min)
    & df["YearsAtCompany"].between(tenure_range[0], tenure_range[1])
]
if overtime != "All":
    filtered = filtered[filtered["OverTime"] == overtime]

# ================= TITLE =================
st.title("Employee Engagement & Burnout Dashboard")
st.caption("Palo Alto Networks")

# ================= TABS =================
tab1, tab2, tab3, tab4 = st.tabs([
    "Engagement Health Overview",
    "Burnout Risk Dashboard",
    "Role & Career Stage",
    "Manager Action Panel"
])

# ---------------- TAB 1 ----------------
with tab1:
    col1, col2, col3 = st.columns(3)
    col1.metric("Average Engagement", filtered["EngagementIndex"].mean().round(1))
    col2.metric("Average Burnout Risk", filtered["BurnoutRiskScore"].mean().round(1))
    col3.metric("Employees Shown", len(filtered))

    st.subheader("Engagement Score Distribution")
    fig1 = px.histogram(filtered, x="EngagementIndex", nbins=20)
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("Engagement by Department")
    dept_avg = filtered.groupby("Department")["EngagementIndex"].mean().round(1)
    fig2 = px.bar(dept_avg)
    st.plotly_chart(fig2, use_container_width=True)

# ---------------- TAB 2 ----------------
with tab2:
    st.subheader("Burnout Risk Levels")
    risk_counts = filtered["BurnoutRiskLevel"].value_counts().reindex(["Low", "Medium", "High"]).fillna(0)
    fig3 = px.bar(risk_counts, labels={"index": "Risk Level", "value": "Employees"})
    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Work-Life Balance by Overtime Status")
    fig4 = px.box(filtered, x="OverTime", y="WorkLifeBalance", color="OverTime")
    st.plotly_chart(fig4, use_container_width=True)

    st.subheader("High-Risk Employees")
    st.dataframe(
        filtered[filtered["BurnoutRiskLevel"] == "High"][
            ["Department", "JobRole", "OverTime", "WorkLifeBalance", "BurnoutRiskScore"]
        ]
    )

# ---------------- TAB 3 ----------------
with tab3:
    st.subheader("Engagement by Job Role")
    role_avg = filtered.groupby("JobRole")["EngagementIndex"].mean().sort_values()
    fig5 = px.bar(role_avg, orientation="h")
    st.plotly_chart(fig5, use_container_width=True)

    st.subheader("Engagement by Tenure Band")
    tenure_avg = filtered.groupby("TenureBand", observed=True)["EngagementIndex"].mean()
    fig6 = px.line(tenure_avg, markers=True)
    st.plotly_chart(fig6, use_container_width=True)

    st.subheader("Stagnant vs Non-Stagnant Employees")
    stag_avg = filtered.groupby("StagnationFlag")["EngagementIndex"].mean()
    fig7 = px.bar(stag_avg)
    st.plotly_chart(fig7, use_container_width=True)

# ---------------- TAB 4 ----------------
with tab4:
    st.subheader("Low-Engagement Alerts")
    threshold = st.slider("Alert threshold (Engagement below)", 0, 100, 40)
    alerts = filtered[filtered["EngagementIndex"] < threshold]
    st.warning(f"{len(alerts)} employees below engagement threshold of {threshold}")
    st.dataframe(
        alerts[["Department", "JobRole", "EngagementIndex", "BurnoutRiskLevel"]]
        .sort_values("EngagementIndex")
    )

    st.subheader("Priority Intervention Areas")
    priority = (
        filtered.groupby(["Department", "JobRole"])
        .agg(AvgEngagement=("EngagementIndex", "mean"), Headcount=("EngagementIndex", "count"))
        .reset_index()
        .sort_values("AvgEngagement")
    )
    st.dataframe(priority)
import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_autorefresh import st_autorefresh

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Email Automation Dashboard",
    page_icon="📧",
    layout="wide"
)

# =========================
# AUTO REFRESH
# =========================

st_autorefresh(interval=5000, key="refresh")

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

.stMetric {
    background-color: #1E1E1E;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
}

h1, h2, h3 {
    color: white;
}

</style>
""", unsafe_allow_html=True)

# =========================
# TITLE
# =========================

st.title("📧 AI Email Automation Dashboard")

st.write("### Real-Time Reminder & Email Monitoring System")

# =========================
# LOAD DATA
# =========================

emails_df = pd.read_csv("outputs/email_report.csv")

# =========================
# SIDEBAR FILTERS
# =========================

st.sidebar.header("🔍 Filter Emails")

status_filter = st.sidebar.selectbox(
    "Select Status",
    ["All"] + list(emails_df["Status"].unique())
)

search_email = st.sidebar.text_input("Search Email")

filtered_df = emails_df.copy()

if status_filter != "All":
    filtered_df = filtered_df[
        filtered_df["Status"] == status_filter
    ]

if search_email:
    filtered_df = filtered_df[
        filtered_df["Email"].str.contains(search_email)
    ]

# =========================
# KPIs
# =========================

total_emails = filtered_df.shape[0]

success_count = filtered_df[
    filtered_df["Status"] == "Sent"
].shape[0]

failed_count = filtered_df[
    filtered_df["Status"] == "Failed"
].shape[0]

success_rate = (
    success_count / total_emails * 100
    if total_emails > 0 else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("📨 Total Emails", total_emails)

col2.metric("✅ Sent", success_count)

col3.metric("❌ Failed", failed_count)

col4.metric("📈 Success Rate", f"{success_rate:.1f}%")

st.markdown("---")

# =========================
# STATUS CHART
# =========================

st.subheader("📊 Email Status Distribution")

status_data = filtered_df["Status"].value_counts().reset_index()

status_data.columns = ["Status", "Count"]

fig1 = px.pie(
    status_data,
    names="Status",
    values="Count",
    height=300
)

st.plotly_chart(fig1, use_container_width=False)

# =========================
# EMAIL TIMELINE
# =========================

st.subheader("📅 Email Timeline")

filtered_df["Timestamp"] = pd.to_datetime(
    filtered_df["Timestamp"]
)

timeline_data = (
    filtered_df.groupby(
        filtered_df["Timestamp"].dt.hour
    ).size().reset_index(name="Emails")
)

fig2 = px.line(
    timeline_data,
    x="Timestamp",
    y="Emails",
    markers=True,
    height=300
)

st.plotly_chart(fig2, use_container_width=False)

# =========================
# STATUS BAR CHART
# =========================

st.subheader("📈 Success vs Failed Emails")

fig3 = px.bar(
    status_data,
    x="Status",
    y="Count",
    height=300
)

st.plotly_chart(fig3, use_container_width=False)

# =========================
# EMAIL TABLE
# =========================

st.subheader("📄 Email Report Table")

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=300
)

# =========================
# DOWNLOAD BUTTON
# =========================

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Report",
    data=csv,
    file_name="filtered_email_report.csv",
    mime="text/csv"
)

# =========================
# FOOTER
# =========================

st.markdown("---")

st.write(
    "✅ Built using Python, Streamlit, Plotly & Automation"
)
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Email Automation Dashboard",
    page_icon="📧",
    layout="wide"
)

# =========================
# TITLE
# =========================

st.title("📧 Email Automation Dashboard")

st.write("### Smart Email Analytics System")

# =========================
# LOAD REPORT
# =========================

df = pd.read_csv("outputs/email_report.csv")

# =========================
# KPIs
# =========================

total_emails = len(df)

sent_count = len(df[df["Status"].str.contains("Sent")])

failed_count = len(df[df["Status"] == "Failed"])

success_rate = (sent_count / total_emails) * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("📨 Total Emails", total_emails)

col2.metric("✅ Sent", sent_count)

col3.metric("❌ Failed", failed_count)

col4.metric("📈 Success Rate", f"{success_rate:.1f}%")

# =========================
# STATUS CHART
# =========================

st.subheader("📊 Email Status Analysis")

status_counts = df["Status"].value_counts()

fig1, ax1 = plt.subplots(figsize=(3,2))

status_counts.plot(
    kind="bar",
    ax=ax1
)

st.pyplot(fig1)

# =========================
# PIE CHART
# =========================

st.subheader("🥧 Success vs Failure")

fig2, ax2 = plt.subplots(figsize=(2.5,2.5))

status_counts.plot(
    kind="pie",
    autopct="%1.1f%%",
    ax=ax2
)

plt.ylabel("")

st.pyplot(fig2)

# =========================
# REPORT TABLE
# =========================

st.subheader("📄 Email Report")

st.dataframe(df)

# =========================
# DOWNLOAD BUTTON
# =========================

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Report",
    data=csv,
    file_name="email_report.csv",
    mime="text/csv"
)

# =========================
# FOOTER
# =========================

st.markdown("---")

st.write("✅ Built using Python, SMTP, Pandas & Streamlit")
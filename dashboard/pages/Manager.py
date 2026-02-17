import streamlit as st
import pandas as pd
import requests
from datetime import datetime, timedelta

API_URL = "http://127.0.0.1:8000"
def logout():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.switch_page("Home.py")
    
with st.sidebar:
    st.markdown(f"👤 Logged in as **{st.session_state.role}**")
    if st.button("🚪 Logout"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.switch_page("Home.py")

st.set_page_config(page_title="Manager Dashboard", layout="wide")

# -------------------- ACCESS CONTROL --------------------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("Please login first")
    st.stop()

if st.session_state.role != "Manager":
    st.error("Access denied: Manager only")
    st.stop()

# -------------------- CONSTANTS --------------------
DEPARTMENTS = [
    "Front Office",
    "Housekeeping",
    "Food & Beverage",
    "Engineering",
    "IT Support",
    "Operations"
]

DEFAULT_SLA = {
    "High": 24,     # hours
    "Medium": 48,
    "Low": 72
}

# -------------------- HEADER --------------------
st.title("📊 Manager Dashboard")
st.caption("Hotel Complaint Intelligence & Task Oversight")
st.divider()

# -------------------- KPI PLACEHOLDER --------------------
open_count = 0
resolved_count = 0
on_time = 0

if "tickets" in st.session_state:
    for t in st.session_state["tickets"]:
        if t["status"] == "Resolved":
            resolved_count += 1
            if t.get("resolved_on") and t.get("deadline"):
                if t["resolved_on"] <= t["deadline"]:
                    on_time += 1
        elif t["status"] in ["Open", "Assigned"]:
            open_count += 1

col1, col2, col3 = st.columns(3)
col1.metric("Open Issues", open_count)
col2.metric("Resolved Issues", resolved_count)
col3.metric("Resolved On Time", on_time)

st.divider()

# -------------------- CSV UPLOAD --------------------
st.subheader("📁 Upload Weekly / Monthly Reviews CSV")

uploaded_file = st.file_uploader(
    "CSV must contain a column named 'review'",
    type=["csv"]
)

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    if "review" not in df.columns:
        st.error("CSV must contain a 'review' column")
        st.stop()

    st.success(f"{len(df)} reviews loaded")

    if st.button("Analyze Reviews"):
        tickets = []
        appreciations = []

        with st.spinner("Running ML analysis..."):
            for review in df["review"]:
                res = requests.post(
                    f"{API_URL}/analyze-review",
                    json={"review": review}
                ).json()

                for t in res.get("issues", []):
                   
                    tickets.append(t)

                appreciations.extend(res.get("appreciations", []))

        st.session_state["tickets"] = tickets
        st.session_state["appreciations"] = appreciations

        st.success("Analysis complete")

st.divider()



# -------------------- ISSUES TABLE --------------------
st.subheader("🚨 Issues & Task Tracking")

if "tickets" in st.session_state and st.session_state["tickets"]:
    df_issues = pd.DataFrame(st.session_state["tickets"])

    df_display = df_issues[[
        "ticket_id",
        "issue_text",
        "issue_type",
        "department",
        "priority",
        "confidence",
        "status"
    ]]

    st.dataframe(df_display, use_container_width=True)

else:
    st.info("No issues available")



if "tickets" in st.session_state and st.session_state["tickets"]:
    if st.button("Auto-Assign Issues to Respective Departments"):
        now = datetime.now()
        for t in st.session_state["tickets"]:
            t["assigned_to"] = t["department"]
            t["assigned_on"] = now
            t["deadline"] = now + timedelta(hours=t.get("sla_hours", 24))
            t["status"] = "Assigned"

        st.success("All issues auto-assigned to respective departments")




# -------------------- APPRECIATIONS --------------------
st.subheader("🌟 Appreciations")

if "appreciations" in st.session_state and st.session_state["appreciations"]:
    app_df = pd.DataFrame(st.session_state["appreciations"])
    st.dataframe(app_df[["text", "department"]], use_container_width=True)
else:
    st.info("No appreciations recorded")

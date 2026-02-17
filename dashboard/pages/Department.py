import streamlit as st
from datetime import datetime
import os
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


st.set_page_config(page_title="Department Dashboard", layout="wide")

# -------------------- ACCESS CONTROL --------------------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("Please login first")
    st.stop()

if st.session_state.role == "Manager":
    st.error("Managers cannot access Department Dashboard")
    st.stop()

DEPARTMENT = st.session_state.role

# -------------------- STORAGE FOR PROOFS --------------------
PROOF_DIR = "uploaded_proofs"
os.makedirs(PROOF_DIR, exist_ok=True)

# -------------------- HEADER --------------------
st.title(f"🧩 {DEPARTMENT} Dashboard")
st.caption("Assigned Issues • SLA Tracking • Proof-based Resolution")
st.divider()

# -------------------- FETCH ASSIGNED TICKETS --------------------
tickets = st.session_state.get("tickets", [])

assigned_tickets = [
    t for t in tickets
    if t.get("assigned_to") == DEPARTMENT
]

# -------------------- KPI SUMMARY --------------------
total = len(assigned_tickets)
resolved = sum(1 for t in assigned_tickets if t["status"] == "Resolved")
overdue = sum(
    1 for t in assigned_tickets
    if t["status"] != "Resolved"
    and t.get("deadline")
    and datetime.now() > t["deadline"]
)

c1, c2, c3 = st.columns(3)
c1.metric("Assigned Issues", total)
c2.metric("Resolved", resolved)
c3.metric("Overdue", overdue)

st.divider()

# -------------------- TICKET LIST --------------------
if not assigned_tickets:
    st.info("No issues assigned to your department yet.")
    st.stop()

for idx, t in enumerate(assigned_tickets):
    with st.container():
        col1, col2, col3, col4, col5, col6 = st.columns([2, 2, 1.5, 2, 2, 2])

        col1.markdown(f"**Ticket ID**: {t['ticket_id']}")
        col2.markdown(f"**Issue**: {t['issue_type']}")
        col3.markdown(f"**Priority**: {t['priority']}")

        # -------- Deadline Display --------
        if t.get("deadline"):
            col4.markdown(
                f"**Deadline:**  \n{t['deadline'].strftime('%d %b %Y, %H:%M')}"
            )
        else:
            col4.markdown("**Deadline:** Not set")

        # -------- Status --------
        if t["status"] == "Resolved":
            col5.success("Resolved")
        elif t.get("deadline") and datetime.now() > t["deadline"]:
            col5.error("Overdue")
        else:
            col5.warning("Assigned")

        # -------- Proof Upload --------
        proof = col6.file_uploader(
            "Upload Resolution Proof",
            type=["png", "jpg", "jpeg", "pdf"],
            key=f"proof_{idx}"
        )

        if proof:
            file_path = os.path.join(
                PROOF_DIR,
                f"{t['ticket_id']}_{proof.name}"
            )
            with open(file_path, "wb") as f:
                f.write(proof.getbuffer())
            t["proof"] = file_path
            col6.success("Proof uploaded")

        # -------- Resolve Button (Proof Required) --------
        if t["status"] != "Resolved":
            if st.button("Mark as Resolved", key=f"resolve_{idx}"):
                if not t.get("proof"):
                    st.error("Please upload proof before resolving.")
                else:
                    t["status"] = "Resolved"
                    t["resolved_on"] = datetime.now()
                    st.success("Issue marked as resolved")

    st.divider()

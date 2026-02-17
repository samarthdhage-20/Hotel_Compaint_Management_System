import streamlit as st

st.set_page_config(page_title="Hotel QMS Login", layout="centered")

# -------------------- APP HEADER --------------------
st.title("🏨 Hotel Quality Management System")
st.caption("Internal Operations & Complaint Intelligence")
st.divider()

# -------------------- SESSION INIT --------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "role" not in st.session_state:
    st.session_state.role = None

# -------------------- LOGOUT / SWITCH USER --------------------
if st.session_state.logged_in:
    st.info(f"Currently logged in as **{st.session_state.role}**")

    if st.button("🔁 Logout & Switch User"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

    st.divider()

# -------------------- LOGIN FORM (ONLY IF NOT LOGGED IN) --------------------
ROLES = [
    "Manager",
    "Front Office",
    "Housekeeping",
    "Food & Beverage",
    "Engineering",
    "IT Support",
    "Operations"
]

login_btn = False  # 🔑 IMPORTANT: default value

if not st.session_state.logged_in:
    with st.form("login_form"):
        role = st.selectbox("Select Department / Role", ROLES)
        password = st.text_input("Password", type="password")
        login_btn = st.form_submit_button("Login")

    def authenticate(role, password):
        if role == "Manager" and password == "manager123":
            return True
        elif role != "Manager" and password == "dept123":
            return True
        return False

    if login_btn:
        if authenticate(role, password):
            st.session_state.logged_in = True
            st.session_state.role = role
            st.success(f"Logged in as {role}")
            st.rerun()
        else:
            st.error("Invalid credentials")

# -------------------- ROLE-BASED REDIRECT --------------------
if st.session_state.logged_in:
    if st.session_state.role == "Manager":
        st.switch_page("pages/Manager.py")
    else:
        st.switch_page("pages/Department.py")

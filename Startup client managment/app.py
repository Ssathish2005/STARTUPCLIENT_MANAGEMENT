# Import Streamlit
import streamlit as st

# Import database setup function
from database import create_table

# Import login function
from auth import login

# Import dashboards
from dashboards.manager import manager_dashboard
from dashboards.team_lead import team_lead_dashboard
from dashboards.team_member import team_member_dashboard


# ------------------------------------------------
# Page configuration (must be first Streamlit command)
# ------------------------------------------------
st.set_page_config(
    page_title="Startup Client Manager",
    page_icon="📊",
    layout="wide"
)

# ------------------------------------------------
# Ensure database table exists
# ------------------------------------------------
create_table()

# ------------------------------------------------
# App Title
# ------------------------------------------------
st.title("📊 Startup Client Management System")

# ------------------------------------------------
# Initialize session state
# ------------------------------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ------------------------------------------------
# Login Section
# ------------------------------------------------
if not st.session_state.logged_in:
    login()

# ------------------------------------------------
# After Login
# ------------------------------------------------
else:

    role = st.session_state.role
    username = st.session_state.username

    # ---------------- Sidebar ----------------
    st.sidebar.title("📂 Navigation")

    st.sidebar.write("👤 Logged in as:")
    st.sidebar.success(username)

    st.sidebar.write("🔑 Role:")
    st.sidebar.info(role)

    st.sidebar.divider()

    # Logout button
    if st.sidebar.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.rerun()

    # ---------------- Dashboard Routing ----------------
    if role == "Manager":
        st.header("👨‍💼 Manager Dashboard")
        manager_dashboard()

    elif role == "Team Lead":
        st.header("👨‍💻 Team Lead Dashboard")
        team_lead_dashboard()

    elif role == "Team Member":
        st.header("")
        team_member_dashboard()
import streamlit as st
from database import get_tasks, update_status, calculate_days_left

def team_member_dashboard():
    st.header("🧑‍💻 Team Member Dashboard")

    # Logout button
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    username = st.session_state.username
    tasks = get_tasks()

    # Filter tasks assigned to logged-in member
    member_tasks = tasks[tasks["assigned_to"] == username]

    # ---------------- Deadline Alerts ----------------
    st.subheader("⏰ Deadline Alerts (5 Days)")
    for _, row in member_tasks.iterrows():
        days_left = calculate_days_left(row["deadline"])
        if 0 <= days_left <= 5:
            st.warning(f"{row['client']} deadline in {days_left} days")

    # ---------------- Task List ----------------
    st.subheader("📋 Your Tasks")

    for _, row in member_tasks.iterrows():

        st.write(f"**Client:** {row['client']}")

        # ---------------- Status Color Indicator ----------------
        if row["status"] == "Completed":
            st.success("Status: Completed")
        elif row["status"] == "In Progress":
            st.warning("Status: In Progress")
        else:
            st.info("Status: New")

        st.write(f"**Deadline:** {row['deadline']}")

        # Dropdown to update status
        new_status = st.selectbox(
            "Update Status",
            ["New", "In Progress", "Completed"],
            key=row["id"]
        )

        # Update button
        if st.button("Update", key=f"btn{row['id']}"):
            update_status(row["id"], new_status)
            st.success("Status Updated Successfully")
            st.rerun()

        st.divider()
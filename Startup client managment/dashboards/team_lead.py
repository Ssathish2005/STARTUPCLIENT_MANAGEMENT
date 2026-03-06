import streamlit as st
from datetime import date
from database import add_task, get_tasks, calculate_days_left

def team_lead_dashboard():
    st.header("")

    # Logout button
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    # Assign new task
    st.subheader("Assign Task")

    client = st.text_input("Client Name")
    team = st.text_input("Team Name")
    assigned_to = st.selectbox("Assign To", ["member1", "member2"])
    status = st.selectbox("Status", ["New", "In Progress"])
    deadline = st.date_input("Deadline", date.today())

    if st.button("Assign Task"):
        add_task(client, team, assigned_to, status, deadline.isoformat())
        st.success("Task Assigned")
        st.rerun()

    # Show upcoming deadlines (5 days alert)
    st.subheader("Upcoming Deadlines (5 Days)")
    tasks = get_tasks()

    for _, row in tasks.iterrows():
        days_left = calculate_days_left(row["deadline"])
        if 0 <= days_left <= 5:
            st.warning(
                f"{row['client']} → {row['assigned_to']} "
                f"({days_left} days left)"
            )

    st.subheader("All Tasks")
    st.dataframe(tasks)
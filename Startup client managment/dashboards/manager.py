import streamlit as st
import pandas as pd
from database import get_tasks, calculate_days_left

def manager_dashboard():
    st.header("")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    tasks = get_tasks()

    # ---------------- Urgent Deadline Alerts ----------------
    st.subheader("⚠ Urgent Deadlines (2 Days)")
    for _, row in tasks.iterrows():
        days_left = calculate_days_left(row["deadline"])
        if 0 <= days_left <= 2:
            st.error(
                f"🚨 URGENT: Team {row['team']} → "
                f"{row['client']} ({days_left} days left)"
            )

    if not tasks.empty:

        # ---------------- Team Summary ----------------
        team_summary = tasks.groupby("team").agg(
            total_tasks=("id", "count"),
            new_tasks=("status", lambda x: (x == "New").sum()),
            progress_tasks=("status", lambda x: (x == "In Progress").sum()),
            completed_tasks=("status", lambda x: (x == "Completed").sum())
        ).reset_index()

        # Determine overall team status
        def overall_status(row):
            if row["completed_tasks"] == row["total_tasks"]:
                return "Completed"
            elif row["progress_tasks"] > 0:
                return "In Progress"
            else:
                return "New"

        team_summary["overall_status"] = team_summary.apply(overall_status, axis=1)

        st.subheader("📊 Team Summary")
        st.dataframe(team_summary[["team", "overall_status", "total_tasks"]])

        # ---------------- Global Status Metrics ----------------
        new = len(tasks[tasks["status"] == "New"])
        progress = len(tasks[tasks["status"] == "In Progress"])
        completed = len(tasks[tasks["status"] == "Completed"])

        st.subheader("📈 Task Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric("🆕 New Tasks", new)
        col2.metric("🔄 In Progress", progress)
        col3.metric("✅ Completed", completed)

        # ---------------- Chart ----------------
        chart_data = pd.DataFrame({
            "Status": ["New", "In Progress", "Completed"],
            "Count": [new, progress, completed]
        })

        st.bar_chart(chart_data.set_index("Status"))

    else:
        st.info("No tasks available yet.")
from datetime import date

import streamlit as st

from src.database import run

st.title("⏰ Reminders")

with st.form("add", clear_on_submit=True):
    task = st.selectbox("Task", ["Irrigation", "Spraying", "Fertilizing", "Crop inspection"])
    crop = st.text_input("Crop or field")
    due = st.date_input("Date", value=date.today())
    if st.form_submit_button("Add reminder"):
        if crop.strip():
            run("INSERT INTO reminders (task, crop, due) VALUES (?, ?, ?)",
                (task, crop.strip(), due.isoformat()))
        else:
            st.warning("Enter a crop or field name.")

rows = run("SELECT id, task, crop, due FROM reminders WHERE done = 0 ORDER BY due")
if not rows:
    st.write("No pending reminders.")

for rid, task, crop, due in rows:
    left, right = st.columns([4, 1])
    flag = "🔴 Due" if due <= date.today().isoformat() else "🟢 Upcoming"
    left.write(f"{flag}: {task}, {crop} ({due})")
    if right.button("Done", key=f"done{rid}"):
        run("UPDATE reminders SET done = 1 WHERE id = ?", (rid,))
        st.rerun()
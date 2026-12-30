from datetime import date

import streamlit as st

from src.database import run

st.title("📒 Crop History")

with st.form("add", clear_on_submit=True):
    crop = st.text_input("Crop or field")
    seen = st.date_input("Date observed", value=date.today())
    note = st.text_area("What did you see?")
    if st.form_submit_button("Save"):
        if crop.strip() and note.strip():
            run("INSERT INTO history (seen, crop, note) VALUES (?, ?, ?)",
                (seen.isoformat(), crop.strip(), note.strip()))
        else:
            st.warning("Enter both the crop and a note.")

rows = run("SELECT seen, crop, note FROM history ORDER BY seen DESC, id DESC")
if not rows:
    st.write("No observations yet.")

for seen, crop, note in rows:
    st.write(f"{seen}: {crop}")
    st.text(note)
import json

import streamlit as st

import calendar_tools
import guardrail
from ai import ask_ai

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"]


def to_items(rows):
    """Turn table rows back into calendar items."""
    return [{**row, "hashtags": str(row.get("hashtags") or "").split()}
            for row in rows]


st.title("Content Calendar Planner")

with st.form("plan_form"):
    topics_text = st.text_area("Topics (comma separated)")
    number = st.number_input("Days to plan", min_value=1, max_value=7, value=7)
    submitted = st.form_submit_button("Generate")

if submitted:
    topics = [t.strip() for t in topics_text.split(",") if t.strip()]
    if not topics:
        st.warning("Please enter at least one topic.")
    elif guardrail.find_banned(" ".join(topics)):
        st.error("Please remove banned words from your topics.")
    else:
        with st.spinner("Creating your calendar..."):
            result = calendar_tools.generate_calendar(
                topics, DAYS[:int(number)], ask_ai)
        if result:
            st.session_state["calendar"] = result
            st.session_state["version"] = st.session_state.get("version", 0) + 1
        else:
            st.error("Couldn't create the calendar. Check the terminal.")

if "calendar" in st.session_state:
    rows = [{**item, "hashtags": " ".join(map(str, item["hashtags"]))}
            for item in st.session_state["calendar"]]

    edited = st.data_editor(
        rows,
        disabled=["day"],
        hide_index=True,
        key=f"editor_{st.session_state.get('version', 0)}",
    )

    current = to_items(edited)
    for item in current:
        found = guardrail.check_item(item)
        if found:
            st.warning(f"{item['day']} contains: {', '.join(found)}. "
                       "Edit or regenerate it.")
    for i, item in enumerate(current):
        if st.button(f"Regenerate {item['day']}", key=f"regen_{i}"):
            with st.spinner(f"Rewriting {item['day']}..."):
                new_item = calendar_tools.regenerate_day(item, ask_ai)
            if new_item:
                current[i] = new_item  # only this row changes
                st.session_state["calendar"] = current
                st.session_state["version"] = st.session_state.get("version", 0) + 1
                st.rerun()
            else:
                st.error("Couldn't regenerate. Your old post is unchanged.")

    if st.button("Save changes"):
        calendar_tools.save_calendar(current)
        st.success("Saved to calendar.json")

    st.download_button(
        "Download calendar.json",
        data=json.dumps(current, indent=2, ensure_ascii=False, default=str),
        file_name="calendar.json",
        mime="application/json",
    )

    text = "\n\n".join(
        f"{r['day']} ({r['type']}): {r['topic']}\n{r['text']}\n"
        f"{' '.join(r['hashtags'])}"
        for r in current)

    st.download_button("Download as text", data=text, file_name="calendar.txt")
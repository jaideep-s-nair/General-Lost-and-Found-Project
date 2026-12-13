import streamlit as st
import database as db

from ui import report_form, show_items


# Page configuration
st.set_page_config(
    page_title="College Lost & Found"
)


# Initialize database
db.create_table()


# Main heading
st.title("College Lost & Found")

st.caption(
    "Use a campus pickup point. Keep personal details off the board."
)


# Display registration form
report_form()


# Display all reported items
st.subheader("Item board")

st.button("Refresh board")

show_items()
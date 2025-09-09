import streamlit as st

# Local Imports 
from view_all import view_all_ui # this one what i given in seprate name in  newfile
from add_contact import add_contact_ui
from update_contact import update_contact_ui
from delete_contact import delete_contact_ui
from database import ( # it is telling about  coonecting to db connection
    get_all_contacts,
    add_contact,
    update_contact,
    delete_contact,
    check_db_connection
)

st.title("📱 Contact Manager") 

# Database Connection Check 
if not check_db_connection(): # it is chicking the db connection
    st.error("🚨 Database connection failed! Please ensure MongoDB is running and accessible.")
    st.stop()

# Navigation State Management 
actions = ["View ALL", "Add", "Update", "Delete"]

# Initialize session state for navigation if it doesn't exist
if 'action' not in st.session_state:
    st.session_state.action = "View ALL"

# Callback to update session state when radio button changes
def update_action():
    st.session_state.action = st.session_state.radio_action

# Display the radio button and bind it to session state
st.radio( # action button
    "Choose an action:",
    actions,
    key='radio_action',
    on_change=update_action,
    index=actions.index(st.session_state.action)
)

# Page Routing 
if st.session_state.action == "View ALL":
    view_all_ui(get_all_contacts)
elif st.session_state.action == "Add":
    # Pass a function that allows the add page to navigate back to the main view
    add_contact_ui(add_contact, lambda: st.session_state.update(action="View ALL"))
elif st.session_state.action == "Update":
    update_contact_ui(get_all_contacts, update_contact, lambda: st.session_state.update(action="View ALL"))
elif st.session_state.action == "Delete":
    delete_contact_ui(get_all_contacts, delete_contact, lambda: st.session_state.update(action="View ALL"))

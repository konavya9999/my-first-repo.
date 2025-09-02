import streamlit as st

def delete_contact_ui(get_all_contacts_func, delete_contact_func):
    """
    Renders the UI for deleting a contact.
    """
    st.header("Delete contact")
    all_contacts = get_all_contacts_func()

    # Create a dictionary for the selectbox: { "Name (email)": "contact_id" }
    contact_options = {f"{c['name']} ({c['email']})": str(c['_id']) for c in all_contacts}

    if contact_options:
        selected_contact_display = st.selectbox("Select contact to delete", list(contact_options.keys()), key="delete_contact_select")

        if selected_contact_display:
            contact_id_to_delete = contact_options[selected_contact_display]

            if st.button("Delete Contact"):
                delete_contact_func(contact_id_to_delete)
                st.success(f"Contact '{selected_contact_display}' deleted successfully!")
                st.rerun()
    else:
        st.info("No contacts available to delete.")
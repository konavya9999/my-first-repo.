import streamlit as st
from bson.objectid import ObjectId # it is specifice type of id
def update_contact_ui(get_all_contacts_func, update_contact_func, go_home_func):
    #updating the contact in main i used this update_conact_ui
    st.header("Update contact") # headink
    all_contacts=get_all_contacts_func()
    contact_options={f"{c['name']} ({c['email']})": str(c['_id']) for c in all_contacts}
    if contact_options:
        selected = st.selectbox("Select contact to update", list(contact_options.keys()))
        contact_id = contact_options[selected]
        # Find the selected contact from the list we already fetched, instead of querying the DB again.
        contact = next((c for c in all_contacts if str(c['_id']) == contact_id), None)
        if contact: #i importing tha nmae,email,phone
            name = st.text_input("Name", value=contact.get('name', ''), key=f"update_name_{contact_id}")
            email = st.text_input("Email", value=contact.get('email', ''), key=f"update_email_{contact_id}")
            phone = st.text_input("Phone", value=contact.get('phone', ''), key=f"update_phone_{contact_id}")
            if st.button("Update Contact"):
                update_contact_func(contact_id, name, email, phone)
                st.success("Contact updated!")
                st.rerun()
    else:
        st.info("No contacts available to update.")
    
    
    if st.button("Back"):
        go_home_func()
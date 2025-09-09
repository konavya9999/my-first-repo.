import streamlit as st

def view_all_ui(get_all_contact_func):
    st.header("📋 All Contacts")
    all_contacts = get_all_contact_func()  # Call the function to get the contact list
    
    if not all_contacts:
        st.info("No contacts found. Use the 'Add' page to create one.")
    else:
        for contact in all_contacts:
            # Use .get() for safety in case a field is missing from a document
            st.write(f"**{contact.get('name', 'N/A')}** | 📞 {contact.get('phone', 'N/A')} | 📧 {contact.get('email', 'N/A')}")
    
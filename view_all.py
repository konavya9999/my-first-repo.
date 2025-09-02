import streamlit as st
def view_all_ui(get_all_contact_func):
    st.header("View all contacts")
    all_contacts=get_all_contact_func()
    for contact in all_contacts:
        st.write(f"*Name*{contact['name']}")
        st.write(f"Email:{contact.get('email','')}")
        st.write(f"Phone:{contact.get('phone','')}")
        st.write("___")
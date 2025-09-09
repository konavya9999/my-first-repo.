import streamlit as st

def add_contact_ui(add_contact_func, go_home_func):
    st.header("➕ Add a New Contact")

    name = st.text_input("Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone")

    if st.button("Add Contact"):
        if name:  # Basic validation to ensure name is not empty
            add_contact_func(name, email, phone)
            st.success("Contact added successfully!")
        else:
            st.warning("Please enter a name.")

    if st.button("Back"):
        go_home_func()

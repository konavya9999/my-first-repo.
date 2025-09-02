import streamlit as st
 
def add_contact_ui(add_contact_func):
    st.header("Add contact")
    name=st.text_input("Name")
    phone =st.text_input("Phone")
    email=st.text_input("Email")
    if st.button("add_contact"):
        add_contact_func(name,phone,email)
        st.success("contact added successfully")

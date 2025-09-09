import streamlit as st

# Title and description
st.title("📇 Contact Manager")
st.write("Welcome to your personal contact book. Choose an action below:")

# Buttons for actions
col1, col2 = st.columns(2)

with col1:
    if st.button("➕ Add Contact"):
        st.session_state.page = "add"
        st.text_input("Name")
        st.text_input("Phone")
        st.text_input("Email")
        st.button("Save Contact")
        st.button("back")


    if st.button("🔍 View Contacts"):
        st.session_state.page = "view" 
        st.text_input("name")
        st.text_input("phone")
        st.text_input("email")
        st.button("all contacts")
        st.button("back")
# Buttons for actions
col3, col4 = st.columns(4)


with col3:
    if st.button("📝 Update Contacts"):
        st.session_state.page = "update"
        st.text_input("Name")
        st.text_input("Phone")
        st.text_input("Email")
        st.button("Update Contact")
        st.button("⬅️ Back")

    if st.button("❌ Delete Contacts"):
        st.session_state.page = "delete"
        st.text_input("Name")
        st.text_input("Phone")
        st.text_input("Email")
        st.button("Delete Contact")
        st.button("⬅️ Back")

import streamlit as st # i am importing the streamlit

# Initialize session state
if "page" not in st.session_state: #it show the home page
    st.session_state.page = "home" # session_ state means its

if "contacts" not in st.session_state: #
    st.session_state.contacts = []


def go_home():
    st.session_state.page = "home"


#  HOME PAGE 
if st.session_state.page == "home":
    st.title("📇 Contact Manager")
    st.write("Welcome to your personal contact book. Choose an action below:")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("➕ Add Contact"):
            st.session_state.page = "add"
            st.rerun()

        if st.button("🔍 View Contacts"):
            st.session_state.page = "view"
            st.rerun()

    with col2:
        if st.button("📝 Update Contacts"):
            st.session_state.page = "update"
            st.rerun()

        if st.button("❌ Delete Contacts"):
            st.session_state.page = "delete"
            st.rerun()


#  ADD PAGE
elif st.session_state.page == "add":
    st.subheader("Add New Contact")
    name = st.text_input("Name")
    phone = st.text_input("Phone")
    email = st.text_input("Email")

    if st.button("Save Contact"):
        if name and phone and email:
            st.session_state.contacts.append(
                {"name": name, "phone": phone, "email": email}
            )
            st.success("✅ Contact added successfully!")
            go_home()
        else:
            st.warning("⚠️ Please fill all fields.")

    if st.button("⬅️ Back"):
        go_home()
        st.rerun()


#  VIEW PAGE 
elif st.session_state.page == "view":
    st.subheader("All Contacts")
    if st.session_state.contacts:
        for i, c in enumerate(st.session_state.contacts, start=1):
            st.write(f"**{i}. {c['name']}**")
            st.write(f"📞 {c['phone']}")
            st.write(f"✉️ {c['email']}")
            st.write("---")
    else:
        st.info("📭 No contacts found. Add some first!")

    if st.button("⬅️ Back"):
        go_home()
        st.rerun()


# UPDATE PAGE 
elif st.session_state.page == "update":
    st.subheader("Update Contact")
    if st.session_state.contacts:
        names = [c["name"] for c in st.session_state.contacts]
        selected = st.selectbox("Select contact to update", names)

        new_phone = st.text_input("New Phone")
        new_email = st.text_input("New Email")

        if st.button("Update Contact"):
            for c in st.session_state.contacts:
                if c["name"] == selected:
                    if new_phone:
                        c["phone"] = new_phone
                    if new_email:
                        c["email"] = new_email
            st.success("✅ Contact updated successfully!")
            go_home()
            st.rerun()
    else:
        st.info("📭 No contacts available to update.")

    if st.button("⬅️ Back"):
        go_home()
        st.rerun()


#  DELETE PAGE
elif st.session_state.page == "delete":
    st.subheader("Delete Contact")
    if st.session_state.contacts:
        names = [c["name"] for c in st.session_state.contacts]
        selected = st.selectbox("Select contact to delete", names)

        if st.button("Delete Contact"):
            st.session_state.contacts = [
                c for c in st.session_state.contacts if c["name"] != selected
            ]
            st.success("🗑️ Contact deleted successfully!")
            go_home()
            st.rerun()
    else:
        st.info("📭 No contacts available to delete.")

    if st.button("⬅️ Back"):
        go_home()
        st.rerun()

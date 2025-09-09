import streamlit as st #importing the streamlit 

def delete_contact_ui(get_all_contacts_func, delete_contact_func, go_home_func): 
    #deleting thecontact and by using the delete _contact_ui  is inserting in to main
    """
    Renders the UI for deleting a contact.
    """
    st.header("Delete contact") #it is headink
    all_contacts = get_all_contacts_func() #it is fun

    # Create a dictionary for the selectbox: { "Name (email)": "contact_id" }
    contact_options = {f"{c['name']} ({c['email']})": str(c['_id']) for c in all_contacts}

    if contact_options: # it show the contacts which name should be deleted
        selected_contact_display = st.selectbox("Select contact to delete", list(contact_options.keys()), key="delete_contact_select")

        if selected_contact_display: #in this we have to select the deleted name or contact has it displays
            contact_id_to_delete = contact_options[selected_contact_display]

            if st.button("Delete Contact"): # it is used to delete the contact
                delete_contact_func(contact_id_to_delete)  #it should be delete the id
                st.success(f"Contact '{selected_contact_display}' deleted successfully!")
                st.rerun() 
    else:
        st.info("No contacts available to delete.") #if any contact details are not available it will be empty
    if st.button("Back"): # back to home 
        go_home_func()
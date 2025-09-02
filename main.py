import streamlit as st
from pymongo import MongoClient
from bson.objectid import ObjectId

from view_all import view_all_ui
from add_contact import add_contact_ui
from update_contact import update_contact_ui
from delete_contact import delete_contact_ui

# MongoDB setup
client = MongoClient("mongodb://localhost:27017/")
db = client["Details"]
contacts = db["contacts"]

# Helper functions
def get_all_contacts():
    return list(contacts.find())
def add_contact(name, email, phone):
    contacts.insert_one({"name": name, "email": email, "phone": phone})
def update_contact(contact_id, name, email, phone):
    contacts.update_one({"_id": ObjectId(contact_id)}, {"$set": {"name": name, "email": email, "phone": phone}})
def delete_contact(contact_id):
    contacts.delete_one({"_id": ObjectId(contact_id)})

st.title("📱 Contact Manager")
action = st.radio("Choose an action:", ["View ALL", "Add", "Update", "Delete"])

if action == "View ALL":
    view_all_ui(get_all_contacts)
elif action == "Add":
    add_contact_ui(add_contact)
elif action == "Update":
    update_contact_ui(get_all_contacts, update_contact, contacts)
elif action == "Delete":
    delete_contact_ui(get_all_contacts, delete_contact)


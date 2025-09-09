import os #means environament varible are like hidden in  settings your computer is used to store imformtion 
# like db ,api keys,file path and username.
from pymongo import MongoClient # connect to mongobd to localhost
from bson.objectid import ObjectId # it help to identify the user id
from pymongo.errors import ConnectionFailure #it is used to handles errors  if the db connection fails 

#  Database Setup 
# Use environment variables for sensitive data in a real application
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/") # defult it  connect to localhost
client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000) 
db = client["Details"] #db is client is contain the details
contacts_collection = db["contacts"] #it show the contact collection in db contact

# Connection Check 
def check_db_connection(): #it is a function
    """Pings the database to check for a valid connection."""
    try: # pin to is it connect to db are not we have to  check
        # The ping command is cheap and does not require auth.
        client.admin.command('ping') #it is pin to  command
        return True
    except ConnectionFailure:
        return False

# CRUD Functions 
def get_all_contacts():
    """Returns a list of all contacts from the database."""
    return list(contacts_collection.find()) #it show all contacts  are return in list

def add_contact(name, email, phone): #adding the name,email and phonenumber one by one
    contacts_collection.insert_one({"name": name, "email": email, "phone": phone})

def update_contact(contact_id, name, email, phone): #updateing the contact  by the id  user id
    contacts_collection.update_one({"_id": ObjectId(contact_id)}, {"$set": {"name": name, "email": email, "phone": phone}})

def delete_contact(contact_id): #deleting the contact in the  contact manager
    contacts_collection.delete_one({"_id": ObjectId(contact_id)})
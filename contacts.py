import json
import os

class Contacts:
    def __init__(self):
        self.contacts = {}
        self.load_contacts()
    
    def load_contacts(self):
        if os.path.exists("contacts.json"):
            with open("contacts.json", "r") as f:
                self.contacts = json.load(f)
        else:
            self.contacts = {}
            
    def save_contacts(self):
        with open("contacts.json", "w") as f:
            json.dump(self.contacts, f, indent=4)

    def add_contact(self):
        number=(input("Enter Number (Unique ID): "))
        if number in self.contacts:
            print("Contact with this number already exists!")
            return
        
        name = input("Enter Name: ")
        email = input("Enter Email: ")
        self.contacts[number]={"Name": name, "Email": email}
        self.save_contacts()

        print("Contact added successfully.")
            
    
    def remove_contact(self):
        number=(input("Enter Number to delete: "))
        
        if number in self.contacts:
            del self.contacts[number]
            self.save_contacts()
            print("Contact deleted successfully.")
        
        else:
            print("Contact not found.")            
            
    def search_contact(self):
        number=input("Enter Number to search: ")
    
        if number in self.contacts:
            details=self.contacts[number]
            print(f"Found contact with ID {number}:")
            print(f"Name: {details['Name']}, Email: {details['Email']}")
            
    def update_contact(self):
        number=(input("Enter Number to update: "))
        if number not in self.contacts:
            print("Contact not found.")
            return
        
        new_name=input("Enter New Name: ")
        new_email=input("Enter New Email: ")
        
        self.contacts[number]["Name"]=new_name
        self.contacts[number]["Email"]=new_email
        
        self.save_contacts()
        print("Contact updated successfully.")

       
    
c=Contacts()

while (True):
    print("\n----- CONTACTS MENU -----")
    print("1. Add Contact")
    print("2. Delete Contact")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Exit")
    
    try:
        choice=int(input("Enter Your Choice: "))
    except ValueError:
        print("Only integer value is allowed!!")
        continue
        
    if choice==1:
        c.add_contact()
    
    elif choice==2:
        c.remove_contact()
        
    elif choice==3:
        c.search_contact()
        
    elif choice==4:
        c.update_contact()
        
    elif choice==5:
        print("Exiting Program...")
        break
    
    else:
        print("Enter valid choice!")
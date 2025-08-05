import json
import os

# File name contact.json
filename = "contacts.json"

# Load contacts if file exists means check the file is have or not
def load_contacts():
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return json.load(f) #here load means converting json string to python
    else:
        return []

# Save contacts to file
def save_contacts(contacts):
    with open(filename, "w") as f:
        json.dump(contacts, f, indent=2) #here dump means converting python to json string

# Add a new contact
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")

    contact = {"name": name, "phone": phone}
    contacts = load_contacts()
    contacts.append(contact)
    save_contacts(contacts)
    print("✅ Contact added!")

# View all contacts
def view_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts found.")
    else:
        for c in contacts:
            print(f" {c['name']} - {c['phone']}")

# Search by name of the contact
def search_contact():
    name = input("Enter name to search: ")
    contacts = load_contacts()
    found = False
    for c in contacts:
        if c['name'].lower() == name.lower():
            print(f"👤 Found: {c['name']} - 📞 {c['phone']}")
            found = True
    if not found:
        print("❌ Contact not found.")

# Menu means what that shown in output like homepage
def menu():
    while True:
        print("\n📒 Contact Book")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            print("👋 Goodbye!")
            break
        else:
            print("❗ Invalid choice")

menu()

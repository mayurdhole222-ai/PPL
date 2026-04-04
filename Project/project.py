class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def display(self):
        print(f"Name: {self.name}, Phone: {self.phone}, Email: {self.email}")


contacts = []


def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    
    contact = Contact(name, phone, email)
    contacts.append(contact)
    print("Contact added successfully!\n")


def view_contacts():
    if not contacts:
        print("No contacts found.\n")
    else:
        for contact in contacts:
            contact.display()
    print()


def search_contact():
    name = input("Enter name to search: ")
    found = False

    for contact in contacts:
        if contact.name.lower() == name.lower():
            contact.display()
            found = True
            break

    if not found:
        print("Contact not found.\n")


def update_contact():
    name = input("Enter name to update: ")

    for contact in contacts:
        if contact.name.lower() == name.lower():
            contact.phone = input("Enter new phone: ")
            contact.email = input("Enter new email: ")
            print("Contact updated!\n")
            return

    print("Contact not found.\n")


def delete_contact():
    name = input("Enter name to delete: ")

    for contact in contacts:
        if contact.name.lower() == name.lower():
            contacts.remove(contact)
            print("Contact deleted!\n")
            return

    print("Contact not found.\n")


def menu():
    while True:
        print("===== CONTACT LIST MENU =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            update_contact()
        elif choice == '5':
            delete_contact()
        elif choice == '6':
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.\n")


# Run the program
menu()
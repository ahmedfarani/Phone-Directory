# Studene Name =>   Ahmed Mohammed Al-Farani
# Student ID   =>   1320236338

class Contact:
    def __init__(self, phone, name, age, address, id_Number):
        self.phone=phone
        self.name=name
        self.age=age
        self.address=address
        self.id_Number=id_Number

    def display(self):
        print(f"Phone: {self.phone}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Address: {self.address}")
        print(f"ID Number: {self.id_Number}")
        print("_"*50)

class PhoneDirectory:
    def __init__(self):
        self.contacts=[]

    def isValidPhone(self,phone):
        return phone.startswith("059") and len(phone)==10 and phone.isdigit()
    
    def isValidID(self, id_Number):
        return len(id_Number)==9 and id_Number.isdigit()
    
    def addContact(self):
        phone=input("Please Enter Phone Number (Started With 059): ")

        if not self.isValidPhone(phone):
            print("Invalid Phone Number!!")
            return
        
        #التحقق من تكرار الرقم
        for contact in self.contacts:
            if contact.phone==phone:
                print("This phone number already exists.")
                return
            
        id_Number=input("Please Enter Your National ID Number: ")
        if not self.isValidID(id_Number):
            print("Invalid ID Number!!")
            return
        
        name=input("Please Enter Your Name: ")
        age=input("Please Enter Your Age: ")
        address=input("Please Enter Your Address: ")

        newContact=Contact(phone, name, age, address, id_Number)
        self.contacts.append(newContact)
        print("Your Contact Has Been Added Successfuly")

    def displayAll(self):
        if not self.contacts:
            print("No Contacts Found.")
        else:
            print("\n All Saved Contacts: \n")
            for contact in self.contacts:
                contact.display()

    def search_contact(self):
        if not self.contacts:
            print("No Contacts Available For Search.")
            return
        phone = input("Please Enter Phone Number To Search: ")
        for contact in self.contacts:
            if contact.phone == phone:
                contact.display()
                return
        print("Number Not Found.")

    def delContact(self):
        if not self.contacts:
            print("No Contacts Available To Delete.")
            return
        phone=input("Please Enter Phone Number To Delete: ")
        for contact in self.contacts:
            if contact.phone==phone:
                self.contacts.remove(contact)
                print("Contact Deleted Successfully")
                return
        print("Number Not Found.")

    def updateContact(self):
        if not self.contacts:
            print("No Contacts Available To Update.")
            return
        phone = input("Please Enter Phone Number To Update: ")
        for contact in self.contacts:
            if contact.phone == phone:
                print("Phone number found. Choose The Edit")
                print("1. Name.")
                print("2. Age.")
                print("3. Address.")
                print("4. ID Number.")
                print("5. All Of Them.")
                print("0. Cancel.")

                choice=input("Please Enter Your Choice: ")

                if choice=='1':
                    contact.name=input("Enter The New Name: ")
                elif choice=='2':
                    contact.age=input("Enter The New Age: ")
                elif choice=='3':
                    contact.address=input("Enter The New Address: ")
                elif choice=='4':
                    newID=input("Enter The New National ID Number: ")
                    while not self.isValidID(newID):
                        print("Invalid ID Number!!")
                        newID=input("Re-Enter Your ID Number: ")
                    contact.id_Number=newID
                elif choice=='5':
                    contact.name=input("Enter The New Name: ")
                    contact.age=input("Enter The New Age: ")
                    contact.address=input("Enter The New Address: ")
                    newID=input("Enter The New National ID Number: ")
                    while not self.isValidID(newID):
                        print("Invalid ID Number!!")
                        newID=input("Re-Enter Your ID Number: ")
                    contact.id_Number=newID
                elif choice=='0':
                    print("Editing has been canceled.")
                    return
                else:
                    print("Invalid option!!")
                    return

        print("Phone Number Not Found.")

class LoginSystem:
    def __init__(self):
        self.admin_user="ahmed"
        self.admin_pass="2352"

    def login(self):
        username=input("Please Enter User Name: ")
        password=input("Please Enter Password: ")
        return username==self.admin_user and password==self.admin_pass
    
def welcomeScreen():
    print("*" * 80)
    print("*" + " " * 78 + "*")
    print("*" + " " * 25 + "Welcome , the System is ready now" + " " * 20 + "*")
    print("*" + " " * 78 + "*")
    print("*" * 80)

def main():
    welcomeScreen()
    login=LoginSystem()
    directory=PhoneDirectory()

    while True:
        print("1. Admin Dashboard")
        print("2. Searching For Details About Phone Number")
        print("3. Exit")
        choice = input("Choose (1 / 2 / 3): ")

        if choice=="1":
            if not login.login():
                print("Login Failed. Try Again.")
                continue

            while True:
                print("\n--- Admin Menu ---")
                print("1. Add Phone Number")
                print("2. Show All Phone Numbers")
                print("3. Searching For Details About Phone Number")
                print("4. Delete Phone Number")
                print("5. Update Phone Number Data")
                print("6. Exit")

                adminChoice=input("Please Enter Your Choice: ")

                if adminChoice=='1':
                    directory.addContact()
                elif adminChoice=='2':
                    directory.displayAll()
                elif adminChoice=='3':
                    directory.search_contact()
                elif adminChoice=='4':
                    directory.delContact()
                elif adminChoice=='5':
                    directory.updateContact()
                elif adminChoice=='6':
                    print("Logged Out. Returning To Main Menu...")
                    break
                else:
                    print("Invalid Choice. Try Again.")

        elif choice=='2':
            print("\n =>  Guest Mode  <=")
            directory.search_contact()

        elif choice=='3':
            print("GoodBye!")
            break

        else:
            print("Invalid Input. Please Choose 1, 2 or 3.")

if __name__ == "__main__":
    main()

    # Studene Name =>   Ahmed Mohammed Al-Farani
    # Student ID   =>   1320236338
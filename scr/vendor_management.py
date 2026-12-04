vendors = []
#Change this function so that it is not as long as when the invalid message gets displade it gets hidden by the message before it.
def vendorManagment():
    print("################")
    print("")
    print("Welcome to the vendor management system.")
    print("")
    print("################")
    print("Would you like to:")
    print("[A]dd")
    print("[V]iew")
    print("[U]pdate")
    print("[D]elete")
    while True:
        selected = input("Plese input your choice:").lower()
        if selected == "a":
            addVendor()
            break
        elif selected == "v":
            viewVendor(vendors)
            break
        elif selected == "u":
            updateVendor(vendors)
            break
        elif selected == "d":
            deleteVendor(vendors)
            break
        else:
            print("################")
            print("Invalid input please input one of the following letters. A for Add, V for View, U for Update or D for Delete.")
            print("################")

#add a confirmation message so they know its been added and the option to add another one
def addVendor():
    vendorName = input("Vendor Name: ")
    vendorFoodType = input("Vendor Food Type: ")
    vendorPitch = input("Vendor Pitch Location: ")
    vendor = [vendorName, vendorFoodType, vendorPitch]
    vendors.append(vendor)
    vendorManagment()
    

def viewVendor(vendors):
    for vendor in vendors:
        print("################")
        print(f"Vendor Name: {vendor[0]}")
        print(f"Vendor Food Type: {vendor[1]}")
        print(f"Vendor Pitch Location: {vendor[2]}")
        print("################")
    #Change so if an answer the isnt no gets inputted it doesn't go to vendorManagement
    update = input("Would you like to update the vendor list: ").lower()
    if update == "yes":
        updateVendor(vendors)
    else:
        vendorManagment()
    
def updateVendor(vendors):
    for i, vendor in enumerate(vendors):
        print(f"{i + 1}.{vendor[0]}") #displays the vendor names
    while True:
        try:
            choice = int(input("Which vendor would you like to update: ")) - 1
            if 0 <= choice < len(vendors):
                break
            else:
                print("Please input a valid vendor number.")
        except ValueError:
            print("Please input the number of the vendor.")
    
    print(f"Current Vendor Name: {vendors[choice][0]}")
    print(f"Current Vendor Food Type: {vendors[choice][1]}")
    print(f"Current Vendor Pitch Location: {vendors[choice][2]}")
    print("")
    print("################")
    print("")
    vendors[choice][0] = input("New Vendor Name: ")
    vendors[choice][1] = input("New Vendor Food Type: ")
    vendors[choice][2] = input("New Vendor Pitch Location: ")
    option = input("Would you like to update a different vendor: ").lower()
    if option == "yes":
        updateVendor(vendors)
    else:
        vendorManagment()
    
def deleteVendor(vendors):
    if len(vendors) == 0:
        print("There are no vendors to delete.")
        vendorManagment()
    for i, vendor in enumerate(vendors):
        print(f"{i + 1}.{vendor[0]}") #displays the vendor names
    while True:
        try:
            choice = int(input("Which vendor would you like to Delete: ")) - 1
            if 0 <= choice < len(vendors):
                break
            else:
                print("Please input a valid vendor number.")
        except ValueError:
            print("Please input the number of the vendor.")
    print(f"Vendor Name: {vendors[choice][0]}")
    print(f"Vendor Food Type: {vendors[choice][1]}")
    print(f"Vendor Pitch Location: {vendors[choice][2]}")
    while True:
        confirmation = input("Are you sure you would like to delete this vendor: ").lower()
        if confirmation == "yes":
            vendors.pop(choice)
            break
        elif confirmation == "no":
            option = input("Would you like to delete a different vendor: ").lower()
            if option == "yes":
                deleteVendor(vendors)
                break
            else:
                vendorManagment()
        else:
            print("Please enter a valid answer. Yes/No")
            
vendorManagment()
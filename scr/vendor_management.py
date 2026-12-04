vendors = []

def addVendor():
    vendorName = input("Vendor Name: ")
    vendorFoodType = input("Vendor Food Type: ")
    vendorPitch = input("Vendor Pitch Location: ")
    vendor = [vendorName, vendorFoodType, vendorPitch]
    vendors.append(vendor)
    return
    

def viewVendor(vendors):
    for vendor in vendors:
        print("################")
        print(f"Vendor Name: {vendor[0]}")
        print(f"Vendor Food Type: {vendor[1]}")
        print(f"Vendor Pitch Location: {vendor[2]}")
        print("################")
    update = input("Would you like to update the vendor list: ")
    if update == "yes":
        updateVendor()
    else:
        return
    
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
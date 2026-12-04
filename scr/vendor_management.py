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
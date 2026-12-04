vendors = []

def addVendor():
    vendorName = input("Vendor Name: ")
    vendorFoodType = input("Vendor Food Type: ")
    vendorPitch = input("Vendor Pitch Location: ")
    vendor = [vendorName, vendorFoodType, vendorPitch]
    vendors.append(vendor)
import csv


"""
The main structure for ticket management
of the music festival management system
"""



ticket_record = {}
current_ticket = {}
FIELDNAMES = ["name","price","quantity"]



def read_from_csv(filename = "ticket_files/tickets.csv"):
    iterate = 1
    try:
        with open(filename, mode="r", newline="") as file:
            read = csv.DictReader(file)
            for row in read:
                iterate += 1
                ticket_record[row["name"]] = {
                    "name": row["name"],
                    "price": float(row["price"]),
                    "quantity": int(row["quantity"]),
                }
            return "file successfully read"
    except FileNotFoundError:
        print("File could not be found")
        pass



def write_to_csv(filename = "ticket_files/tickets.csv"):
    try:
        with open(filename, "w") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(ticket_record.values())

        return "file successfully written to"
    except FileNotFoundError:
        print("File could not be found")
        pass

    


def create_ticket(ticket_name, ticket_price, ticket_quantity):
    try:

        current_ticket["name"] = ticket_name
        current_ticket["price"] = ticket_price
        current_ticket["quantity"] = ticket_quantity

        ticket_record[ticket_name] = current_ticket

        #test prints
        #print(current_ticket)
        #print(ticket_record)

        return "ticket created successfully"
    
    except:
        print("failed to create ticket")
        return "failed to create ticket"


def read_ticket():
    print("###Current Tickets###")
    try:
        for ticket_name, ticket in ticket_record.items():
            print(f"Ticket name: {ticket_name}")
            print(f"Price: {ticket["price"]}")
            print(f"Quantity: {ticket["quantity"]}\n")

        return "tickets displayed successfully"

    except:
        print("failed to read ticket")
        return "failed to read ticket"


def update_ticket(update_operation):
    try: 
        if update_operation == "e" or update_operation == "exit":
            return "cancelled ticket update"
        
        if update_operation == "n" or update_operation == "name":
            new_name = input("What do you want the new name to be?: ").lower()
            current_ticket["name"] = new_name

        if update_operation == "p" or update_operation == "price":
            new_price = float(input("What do you want the new price to be?: ")).lower()
            current_ticket["price"] = new_price

        if update_operation == "q" or update_operation == "quantity":
            new_quantity = int(input("What do you want the new quantity to be?: ")).lower()
            current_ticket["quantity"] = new_quantity


        return "ticket updated successfully"
    
    except:
        print("failed to update ticket")


def delete_ticket(ticket_name_to_delete):
    try:
        for ticket_name, ticket in ticket_record.items():
            if ticket_name_to_delete == ticket["name"]:
                current_ticket = ticket
                print(f"The current ticket info is: {current_ticket}")
                break

        else:
                print("Ticket not found")

        deletion_confirmation = input(f"Are you sure you wish to delete {current_ticket["name"]}?: ").lower()
        if deletion_confirmation == "y" or deletion_confirmation == "yes":
            ticket_record.pop(current_ticket["name"])

        else:
            print("deletion aborted")

        return "ticket deleted successfully"

    except:
        print("Failed to delete ticket")









#Loops infinitely until exit is entered

def ticket_core():

    ticket_operation = ""

    read_from_csv()
    #Program introduction
    print("#################################")
    print("Welcome to the ticket management interface")
    print("Here you can create, view, update and delete tickets and their data")
    print("#################################")



    while (ticket_operation != "exit" or ticket_operation != "e"):

        ticket_operation = input("\nwhat do you wish to do?:\n[C]reate\n[R]ead\n[U]pdate\n[D]elete\n").lower()

        if (ticket_operation == "c") or (ticket_operation == "create"):
            print()

            print("###Ticket Creation###")
            try:

                ticket_name = input("Ticket name: ").lower()
                ticket_price = round(float(input("ticket price: ")),3) #TODO take raw input, and move into try catch, and convert and round 
                ticket_quantity = int(input("ticket quantity: "))
                print(f"\ninput ticket info:\nName: {ticket_name}\nPrice: {ticket_price}\nQuantity: {ticket_quantity}")

            except ValueError:
                print("Please enter correct values ")
                continue

            create_ticket_confirmation = input("Are you sure you wish to proceed with these values? ").lower()
            
            if create_ticket_confirmation == "y" or create_ticket_confirmation == "yes":
                create_ticket(ticket_name, ticket_price, ticket_quantity)
                write_to_csv()
            

        elif (ticket_operation == "r") or (ticket_operation == "read"):
            print()
            read_ticket()

        elif (ticket_operation == "u") or (ticket_operation == "update"):
            print()

            print("###Update Tickets###")

            ticket_name_to_update = input("what is the name of the ticket to update?: ").lower()
            for ticket_name, ticket in ticket_record.items():
                    if ticket_name_to_update == ticket["name"]:
                        current_ticket = ticket
                        print(f"The current ticket info is: {current_ticket}")
                        break
            
            else:
                    print("Ticket not found")
                    continue
            
            update_operation = input("Do you wish to change [N]ame, [P]rice, or [Q]uantity?: ").lower()
            update_ticket(update_operation)
            print(ticket_record)
            ticket_record.pop(ticket_name)
            print(ticket_record)
            ticket_record[current_ticket["name"]] = current_ticket
            print(ticket_record)
            write_to_csv()
         

        elif (ticket_operation == "d") or (ticket_operation == "delete"):
            print()
            print("###Delete Tickets###")
            ticket_name_delete = input("What is the name of the ticket to delete?: ").lower()
            delete_ticket(ticket_name_delete)
            write_to_csv()


        elif(ticket_operation == "exit"):
            break

        else:
            print("That is not a valid operation.")


ticket_core()
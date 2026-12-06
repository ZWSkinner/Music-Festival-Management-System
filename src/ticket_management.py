import json


"""
The main structure for ticket management
of the music festival management system
"""

tickets_remaining = 0
ticket_operation = 0

ticket_name = ""
ticket_price = ""
ticket_quantity = ""

ticket_record = [["Standard", 5.00, 500],["VIP", 10.00, 200]]
current_ticket = []

#Program introduction
print("#################################")
print("Welcome to the ticket management interface")
print("#################################")




def create_ticket():
    print("###Ticket Creation###")
    ticket_name = input("Ticket name: ")
    if ticket_name == "e" or  ticket_name == "exit":
        return "cancelled ticket creation"
    ticket_price = round(float(input("ticket price: ")),3) #TODO take raw input, and move into try catch, and convert and round 
    ticket_quantity = int(input("ticket quantity: "))
    print(f"\ninput ticket info:\nName: {ticket_name}\nPrice: {ticket_price}\nQuantity: {ticket_quantity}")

    create_ticket_confirmation = input("Are you sure you wish to proceed with these values? ").lower()
    
    if create_ticket_confirmation == "y" or create_ticket_confirmation == "yes":
        current_ticket.append(ticket_name)
        current_ticket.append(ticket_price)
        current_ticket.append(ticket_quantity)

        ticket_record.append(current_ticket)

        #test prints
        #print(current_ticket)
        #print(ticket_record)
    





def read_ticket():
    print("###Current Tickets###")
    for i in range(len(ticket_record)):
        print(ticket_record[i])



def update_ticket(ticket_name):
    for i in range(len(ticket_record)):
        if ticket_name == ticket_record[i][0]:
            current_ticket = ticket_record[i]
            print(f"The current ticket info is: {current_ticket}")
            break

    else:
            print("Ticket not found")

    update_operation = input("Do you wish to change [N]ame, [P]rice, or [Q]uantity?: ").lower()

    if update_operation == "e" or update_operation == "exit":
        return "cancelled ticket update"
    
    if update_operation == "n" or update_operation == "name":
        new_name = input("What do you want the new name to be?: ")
        current_ticket[0] = new_name

    if update_operation == "p" or update_operation == "price":
        new_price = input("What do you want the new price to be?: ")
        current_ticket[1] = new_price

    if update_operation == "q" or update_operation == "quantity":
        new_quantity = input("What do you want the new quantity to be?: ")  
        current_ticket[2] = new_quantity

    

    

def delete_ticket(ticket_name):
    for i in range(len(ticket_record)):
        if ticket_name == ticket_record[i][0]:
            current_ticket = ticket_record[i]
            print(f"The current ticket info is: {current_ticket}")
            break

    else:
            print("Ticket not found")

    deletion_confirmation = input(f"Are you sure you wish to delete {current_ticket[i]}?: ").lower()
    if deletion_confirmation == "y" or deletion_confirmation == "yes":
        for i in range(i, len(ticket_record)-1):
            ticket_record[i] = ticket_record[i+1]
        
        ticket_record.pop()

    else:
        print("deletion aborted")

    



def buy_ticket(ticket_name):
    for i in range(len(ticket_record)):
        if ticket_name == ticket_record[i][0]:

            current_ticket = ticket_record[i]
            print(f"Current quantity for {current_ticket[0]} is {current_ticket[2]}")

            current_ticket[2] = current_ticket[2] - 1
            print(current_ticket[2])
            print(f"The new quantity for {current_ticket[0]} is {current_ticket[2]}")
            break

    else:
        print("Ticket not found")



#Loops infinitely until exit is entered
# TODO Still need to incorporate exit in every input unless crtl+c
while (ticket_operation != "exit" or ticket_operation != "e"):

    ticket_operation = input("\nwhat do you wish to do?:\n[C]reate\n[R]ead\n[U]pdate\n[D]elete\n[B]uy\n").lower()

    if (ticket_operation == "c") or (ticket_operation == "create"):
        print()
        create_ticket()

    elif (ticket_operation == "r") or (ticket_operation == "read"):
        print()
        read_ticket()

    elif (ticket_operation == "u") or (ticket_operation == "update"):
        print()
        print("###Update Tickets###")
        ticket_name = input("what is the name of the ticket to update?: ")
        update_ticket(ticket_name)

    elif (ticket_operation == "d") or (ticket_operation == "delete"):
        print()
        print("###Delete Tickets###")
        ticket_name = input("What is the name of the ticket to delete?: ")
        delete_ticket(ticket_name)

    elif (ticket_operation == "b") or (ticket_operation == "buy"):
        print()
        print("###Buy Tickets###")
        ticket_name = input("What is the name of the ticket to buy?: ")
        buy_ticket(ticket_name)

    elif(ticket_operation == "exit"):
        break

    else:
        print("That is not a valid operation.")
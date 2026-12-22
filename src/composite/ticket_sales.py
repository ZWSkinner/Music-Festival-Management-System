import csv


ticket_record = {}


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





def buy_ticket(ticket_name):
    try:

        for ticket_name, ticket in ticket_record.items():
            if ticket_name == ticket_record["name"]:
                current_ticket = ticket
                print(f"Current quantity for {current_ticket["name"]} is {current_ticket["quantity"]}")
                current_ticket["quanity"] = current_ticket["quanity"] - 1
                print(f"The new quantity for {current_ticket["name"]} is {current_ticket["quantity"]}\n")
                break

        else:
            print("Ticket not found")

        return "ticket bought successfully"

    except:
        print("Failed to buy ticket")


def composite_core():
     print("#################################")
     print("Welcome to Ticket Sales")
     print("Here you can view and buy tickets; track sales totals and see current availability")
     print("#################################")

     sales_operation = input("What would you like to do?\n").lower()


     if (sales_operation == "b") or (sales_operation == "buy"):
            print()
            print("###Buy Tickets###")
            ticket_name = input("What is the name of the ticket to buy?: ").lower()
            buy_ticket(ticket_name)
            write_to_csv()
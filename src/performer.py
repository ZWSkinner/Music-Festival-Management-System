

def add_performer():
    name = input("Name: ")
    genre = input("genre: ")
    
    while True:
        contact_detail = str(input("Contact Detail: "))
        
        if len(contact_detail) == 10:
            break
        else:
            print("Invalid contact detail. Please enter a 10-digit number.")

 
    
    return name, {"genre": genre, "Contact Detail": contact_detail}

    """
    the view function below allows the user
    to see the records of the performers.
    """
def view_performers(performers):
    while True:
        print("1. View all the records. ")
        print("2. View the records of a performer. ")
        print("3. Exit. ")
        
        choice = input("Enter 1, 2 or 3 (please): ")
        
        if choice == "1":
            for name, details in performers.items():
                print(f"Name: {name}")
                print(f"Genre: {details['genre']}")
                print(f"Contact Detail: {details['Contact Detail']}")
                
        elif choice == "2":
            name = input("Enter the performer's name: ")
            
            if name in performers:
                details = performers[name]
                
                print(f"Name: {name}")
                print(f"Genre: {details['genre']}")
                print(f"Contact Detail: {details['Contact Detail']}")
        elif choice == "3":
            break
                
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")
        
    return performers

def update_performer(performers):
    
    name = input("Please Enter the perfomer's name you wish to update: ")
    
    if name in performers:
        
        genre = input("Enter the new genre: ")
        contact_detail = input("Enter the new contact detail: ")
        performers[name] = {"genre": genre, "Contact Detail": contact_detail}
        
        print(f"Record for {name} has been successfully updated.")
        
    return performers

def delete_performer(performers):
    
    name = input("Please enter the Performer you wish to delete: ")
    
    if name in performers:
        performers.pop(name, None)
        print(f"Record for {name} has been deleted successfully.")
        
    return performers
    
                
                
                
            
    
if __name__ == "__main__":
    record = {}
    
    while True:
    
        print("Welcome to the Music Festival Management System!")
        print("please enter the option you want to perform: ")
        print("1. Add a performer. ")
        print("2. View performers. ")
        print("3. Update a performer's record. ")
        print("4. Delete a performer's record. ")
        print("5. Exit. ")
        
        choice = int(input("Enter 1, 2, 3, 4 or 5 (please): "))
        
        if choice == 1:
            
            performer = add_performer()
            record[performer[0]] = performer[1]
            
        elif choice == 2:
            
            view_performers(record)
            
        elif choice == 3:
            
            update_performer(record)
            
        elif choice == 4:
            
            delete_performer(record)
            
        else:
            break
            
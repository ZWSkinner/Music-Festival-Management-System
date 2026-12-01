record = {}

def add_performer():
    
    name = input("Name: ")
    genre = input("genre: ")
    contact_detail = str(input("Contact Detail: "))
    
    record[name] = {
        "genre": genre,
        "Contact Detail": contact_detail,
    }
    
    return record

    """
    the view function below allows the user
    to see the records of the performers.
    """
def view_performers():
    while True:
        print("1. View all the records. ")
        print("2. View a the records of a performer. ")
        print("3. Exit. ")
        
        choice = int(input("Enter 1, 2 or 3 (please): "))
        
        if choice == 1:
            for name, details in record.items():
                print(f"Name: {name}")
                print(f"Genre: {details['genre']}")
                
            
    
    
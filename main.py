import logic 

def run():
    menu = """
    ----- MENU password store -----
    1 - ADD PASSWORD 
    2 - CHECK PASSWORDS 
    3 - UPDATE PASSWORD 
    4 - DELETE PASSWORD 
    5 - exit 
    """
    while True: 
        print(menu)
        choice = input("Choose number of operation:")

        if choice == "1":
            service = input("Print name of service:")
            password = input("Print password for this service:")
            logic.create_password(service, password)   
        
        elif choice == "2":
            print(logic.check_passwords())    
            
        elif choice == "3":
            service = input("Print name of service:")
            new_password = input("Print NEW password for this service:")
            logic.update_password(service, new_password) 
            
        elif choice == "4":
            service = input("Print name of service:")
            logic.delete_password(service)
            
        elif choice == "5":
            break
    
run()
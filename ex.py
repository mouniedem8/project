users = []

print("WELCOME TO PYTHON BANK")

while True:
    print("\n1. Sign Up")
    print("2. Sign In")
    print("3. Exit")
    
    choice = int(input("Choose an option: "))
    
    match choice:
        case 1:
            user ={ }
            
            print("\n SIGN UP")
            user["Name"] = input("Enter Name: ")
            user["Username"] = input("Enter Username: ").strip()
            user["Email"] = input("Enter Email: ")
            user["password"] = input("Enter Password: ")
            user["Balance"] = int(input("Enter Initial Balance: "))
            
            users.append(user)
            
            print("\nAccount created successfully!")
            print("Welcome to Python Bank,", user["Name"])
        case 2:
            print("\nSIGN IN")
            
            username = input("Enter Username: ").strip()
            password = input("Enter Password: ")
            
            for user in users:
              
                if user["Username"]==username and user["password"]==password:
                    print("\n LOGIN Successful!")
                    print("Welcome Back ,",user["Name"])
                    
                    while True:
                        print("\n BANK MENU")
                        print("1. View Balance")
                        print("2. Deposit")
                        print("3. Withdraw")
                        print("4. Logout")
                        
                        choice = int(input("Choose an option: "))
                        
                        match choice:
                          
                            case 1:
                                print("Current Balance:",user["Balance"])
                                
                            case 2: 
                                amount = int(input("Enter deposit amount:"))
                                user["Balance"] += amount
                                print("Amount Deposited Successfully")
                                print("New Balance:",user["Balance"])
                              
                            case 3:
                               amount = int(input("Enter Withdrawal Amount: "))
                               
                               if amount <= user["Balance"]:
                                   user["Balance"] -= amount
                                   print("Amount Withdrawn Successfully")
                                   print("New Balance:", user["Balance"])
                               else:
                                   print("Invalid Balance!")
                                   
                            case 4:
                                print("Logged out successfully!")
                                break
                              
                            case _:
                                print("Invalid Choice!")
                                
                        break
                      
                    else:
                        print("Invalid Username or Password!")
                        
        case 3:
            print("Thank you for using Python Bank")
            break
          
        case _:
            print("Invalid Choice!")
correct_pass = "admin123"
attempts= 3

while attempts > 0:
    user_pass = input("Enter your password: ")
    
    if user_pass == correct_pass:
        print("Access granted!")
        break
    else:
        attempts -= 1
        print("Incorrect password. You have " + str(attempts) + " attempts left.")
        
        if attempts == 0:
            print("Access denied. No attempts left.")
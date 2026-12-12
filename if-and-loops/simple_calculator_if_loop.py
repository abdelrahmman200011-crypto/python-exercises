while True:
    user_num1 = int(input("Enter a Number (1): "))
    user_num2 = int(input("Enter a Number (2): "))
    user_choice = input("Enter an operation (+, -, *, /) or 'exit' to quit: ")

    if user_choice.lower() == 'exit':
        print("Exiting the calculator. Goodbye!")
        break

    print("=======================================")
    print("       *** MY SMART CALCULATOR ***     ")
    print("=======================================")

    if user_choice == "+":
        add = user_num1 + user_num2
        print("Add (+)       : " + str(user_num1) + " + " + str(user_num2) + " = " + str(add))

    elif user_choice == "-":
        sub = user_num1 - user_num2
        print("Sub (-)       : " + str(user_num1) + " - " + str(user_num2) + " = " + str(sub))

    elif user_choice == "*":
        mul = user_num1 * user_num2
        print("Mul (*)       : " + str(user_num1) + " * " + str(user_num2) + " = " + str(mul))

    elif user_choice == "/":
        if user_num2 == 0:
            print("Error: Cannot divide by zero!")
        else:
            div = user_num1 / user_num2
            print("Div (/)       : " + str(user_num1) + " / " + str(user_num2) + " = " + str(div))

    else:
        print("Invalid choice!")

    print("=======================================")

   
    

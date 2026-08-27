while True:
    num1 = int(input("enter number1 : "))
    num2 = int(input("enter number2 : "))

    print("\n1. Add\n2. Sub\n3. Mul\n4. Div")
    operator = input("Enter your choice: ")

    if operator == '1':
        print("Addition is %s" % (num1 + num2))
    elif operator == '2':
        print("Subraction is %s" % (num1 - num2))
    elif operator == '3':
        print("Multiplication is %s" % (num1 * num2))
    elif operator == '4':
        if num2 == 0:
            print("Cannot divide by zero")
        else:
            print("Division is %s" % (num1 / num2))
    else:
        print("invalid choice..")
        break
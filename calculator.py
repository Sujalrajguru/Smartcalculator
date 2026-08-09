import math
while True:
    print("===========================")
    print("   SMART CALCULATOR")
    print("===========================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Modulus")
    print("8. View History")
    print("9. Clear History")
    print("10. Exit")
    Choice=input("ENTER YOUR CHOICE :") 
    if Choice =="1":
        first_number=float(input("Enter the first number :"))
        second_number=float(input("enter the second number :"))
        result=first_number + second_number
        print("Result :",result)
        with open("history.txt","a") as file:
            file.write(f"{first_number} + {second_number}={result}\n")
    if Choice=="2":
        first_number=float(input("Enter the first number :"))
        second_number=float(input("enter the second number :"))
        result=first_number - second_number
        print("Result :",result)
        with open("history.txt","a") as file:
                file.write(f"{first_number} - {second_number}={result}\n")
    if Choice=="3":
        first_number=float(input("Enter the first number :"))
        second_number=float(input("enter the second number :"))
        result=first_number * second_number
        print("Result :",result)
        with open("history.txt","a") as file:
                file.write(f"{first_number} * {second_number}={result}\n")
    if Choice=="4":
        first_number=float(input("Enter the first number :"))
        second_number=float(input("enter the second number :"))
        result=first_number / second_number
        print("Result :",result)
        with open("history.txt","a") as file:
                file.write(f"{first_number} / {second_number}={result}\n")
    if Choice=="5":
        first_number=float(input("Enter the first number :"))
        second_number=float(input("enter the second number :"))
        result=first_number ** second_number
        print("Result :",result)
        with open("history.txt","a") as file:
                file.write(f"{first_number} ** {second_number}={result}\n")
    if Choice=="6":
        first_number=float(input("Enter the first number :"))
        result= math.sqrt(first_number)
        print("Result :",result)
        with open("history.txt","a") as file:
                file.write(f"math.sqrt {first_number}={result}\n")
    if Choice=="7":
        first_number=float(input("Enter the first number :"))
        second_number=float(input("enter the second number :"))
        result=first_number % second_number 
        print("Result :",result)
        with open("history.txt","a") as file:
                file.write(f"{first_number} % {second_number}={result}\n")
    if Choice=="8":
        with open("history.txt","r") as file:
            print(file.read())
    if Choice=="9":
        with open("history.txt","w") as file:
            file.write("")
        print("History cleared")
    elif Choice=="10":
        print("Goodbye")
        break
    
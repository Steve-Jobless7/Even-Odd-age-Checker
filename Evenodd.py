try:
    age = int(input("Enter your age: "))
    if age < 18:
        print("Error: Please enter a valid age.")
    else:
        print("Age entered is valid.")
        if age % 2 == 0:
            print("The age is Even.")
        else:
            print("The age is Odd.")

except ValueError:
    print("Error: Please enter a numeric value.")
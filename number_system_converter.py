while True:

    print("\n Number system converter ")
    print("1. Decimal to Binary")
    print("2. Binary to Decimal")
    print("3. Decimal to Octal")
    print("4. Decimal to Hexadecimal")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        decimal = int(input("Enter Decimal Number: "))

        binary = bin(decimal)

        print("Binary Number =", binary[2:])

    elif choice == 2:
        binary = input("Enter Binary Number: ")

        decimal = int(binary, 2)

        print("Decimal Number =", decimal)

    elif choice == 3:
        decimal = int(input("Enter Decimal Number: "))

        octal = oct(decimal)

        print("Octal Number =", octal[2:])

    elif choice == 4:
        decimal = int(input("Enter Decimal Number: "))

        hexadecimal = hex(decimal)

        print("Hexadecimal Number =", hexadecimal[2:].upper())

    elif choice == 5:
        print("Thanks")
        break

    else:
        print("Invalid Choice Please Enter Again.")

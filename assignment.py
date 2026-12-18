go = 1

while go != 0:
    print("====================")
    print("  Pattern Designer  ")
    print("====================")

    print("\nWhich pattern would you like to make?")
    print("A. Right-Angle Triangle")
    print("B. Floyd's Triangle")
    print("C. Diamond")

    pattern_choice = input("\nEnter your pattern (A, B, C): ")

    if pattern_choice.upper() == "A":
        print("\n====================")
        print("Right-Angle Triangle")
        print("====================")

        rows = int(input("\nEnter the number of rows: "))

        for i in range(rows):
            for j in range(i+1):
                print("* ", end="")
            print()
    elif pattern_choice.upper() == "B":
        print("\n====================")
        print("  Floyd's Triangle  ")
        print("====================")

        rows = int(input("\nPlease enter the total amount of rows: "))
        number = 1

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                if number < 10:
                    print(number, end="  ")
                    number += 1
                else:
                    print(number, end=" ")
                    number += 1
            print()
    elif pattern_choice.upper() == "C":
        print("\n====================")
        print("      Diamond       ")
        print("====================")

        row = int(input("\nEnter the number of rows: "))

        if row % 2 == 0:
            halfDiamRow = int(row / 2)
        else:
            halfDiamRow = int(row / 2) + 1

        space = halfDiamRow - 1

        for i in range(1, halfDiamRow + 1):
            for j in range(1, space + 1):
                print(" ", end="")

            space -= 1
            num = 1

            for j in range(1, 2 * i):
                print(num, end="")
                num += 1

            print()

        space = 1

        for i in range(1, halfDiamRow):
            for j in range(1, space + 1):
                print(" ", end="")

            space += 1
            num = 1

            for j in range(1, 2 * (halfDiamRow - i)):
                print(num, end="")
                num += 1

            print()
    elif pattern_choice.upper != "A" or pattern_choice.upper != "B" or pattern_choice.upper != "C":
        print("Invalid input")

    redo = input("\nDo you want to go again? ")
    if redo.lower() == "no" or redo.lower() == "nope" or redo.lower() == "nah" or redo.lower() == "no thank" or redo.lower() == "no thank you":
        go = go - 1
    else:
        print()

print("________________________________________")
print("\nThank you for using the Pattern Designer")
print("Diamond Pattern")

rowSize = int(input("Enter the number of rows: "))

if rowSize % 2 == 0:
    halfDiamRow = int(rowSize / 2)
else:
    halfDiamRow = int(rowSize / 2) + 1

space = halfDiamRow - 1

# First half
for i in range(1, halfDiamRow + 1):
    for j in range(1, space + 1):
        print(" ", end="")

    space -= 1
    num = 1

    for j in range(1, 2 * i):
        print(num, end="")
        num += 1

    print()

# Second half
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
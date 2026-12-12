print("Floyd's Triangle")
rows = int(input("Please enter the total amount of rows: "))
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
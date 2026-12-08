
# -*- coding: utf-8 -*-
# Name: Kedi Xu

total = 0.0
count = 0
maximum = None
minimum = None

while True:
    user_input = input("Enter a number or 'done' to finish: ")

    if user_input.strip().lower() == "done":
        break

    number = float(user_input)

    if count == 0:
        maximum = number
        minimum = number
    else:
        if number > maximum:
            maximum = number

        if number < minimum:
            minimum = number

    total = total + number
    count = count + 1

if count > 0:
    average = total / count

    print("Total:", total)
    print("Count:", count)
    print("Maximum:", maximum)
    print("Minimum:", minimum)
    print("Average:", average)
else:
    print("No numbers were entered.")

from random import choice, randint
from datetime import date, timedelta
file1 = "Booking.txt"

classes = ["Gardening", "Metal-Working", "Fencing&Perimeters", "Painting&Decor", "Brick-Laying", "Wood-Working", "Tiling"]
count = {}
times = ["10am-12pm", "12pm-2pm", "2pm-4pm", "4pm-6pm"]

lines = []

def roman(i):
    if i >= 5:
        return "V" + roman(i-5)
    elif i == 0:
        return ""
    elif i == 4:
        return "IV"
    else:
        return "I" * i

fDate = date(2026, 1, 1)
for i in range(35):
    clas = choice(classes)
    count.setdefault(clas, 0)
    count[clas] += 1

    line = f"{clas} {roman(count[clas])}, {fDate}, {choice(times)}\n"
    lines.append(line)

with open(file1, "w") as filewrite:
    filewrite.writelines(lines)
from random import choice, randint
from datetime import date, timedelta
file1 = "Tool_Info.txt"
file2 = "Rental_History.txt"
file3 = "Rental_Detail.txt"

RentalHis = []
RentalDetail = {}

with open(file1, "r") as fileread:
    lines = fileread.readlines()

splits = [line.split(",") for line in lines]
tools = [split[1].strip() for split in splits]
print(tools)

ids = list(range(1000, 1050))

fDate = date(2026, 1, 1)
for i in range(70):
    eDate = fDate + timedelta(days=choice([14, 7]))
    tool = choice(tools)
    RentalHis.append(f"{tool}, {fDate}, {eDate}, {choice(ids)}\n")
    RentalDetail.setdefault(tool, 0)
    RentalDetail[tool] += 1
    fDate += timedelta(randint(1, 3))

with open(file2, "w") as filewrite:
    for h in RentalHis:
        filewrite.write(h)

with open(file3, "w") as filewrite:
    for key in RentalDetail.keys():
        filewrite.write(f"{key}, {RentalDetail[key]}\n")

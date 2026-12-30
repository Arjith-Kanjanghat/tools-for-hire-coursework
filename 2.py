from random import choice, randint
file1 = "Tool_Info.txt"
file2 = "tools.txt"

with open(file2, "r") as fileread:
    lines = fileread.readlines()

seg = []
for i in [line.split(" ") for line in lines]:
    seg += i

def dateSeg(upper):
    date = str(randint(1, upper))
    if len(date) == 1:
        return "0" + date
    return date

i = 1000
with open(file1, "w") as filewrite:
    for tool in seg:
        tool = tool.strip()
        tool = tool.title()
        if len(tool) > 10: continue
        if (tool == ""): continue
        filewrite.write(f"{i}, {tool}, {choice(["Small", "Medium", "Large"])}, {randint(35, 200)}, 2026-{dateSeg(12)}-{dateSeg(27)}\n")#
        i += 1

    

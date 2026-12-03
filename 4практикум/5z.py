with open("input5.txt", "r") as infile:
    lines = infile.readlines()

try:
    a = int(lines[0].strip())
    b = int(lines[1].strip())
    c = int(lines[2].strip())
    result = str(a / b + c)
except ValueError:
    result = "data error"
except ZeroDivisionError:
    result = "division by 0"

with open("output5.txt", "w") as outfile:
    outfile.write(result)

with open("input6.txt", "r") as infile:
    lines = infile.readlines()

try:
    n = int(lines[0].strip())
    if len(lines) - 1 == n:
        result = "YES"
    else:
        result = "NO"
except ValueError:
    result = "ERROR"

with open("output6.txt", "w") as outfile:
    outfile.write(result)

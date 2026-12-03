days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def to_day_of_year(date_str):
    day, month = map(int, date_str.split("."))
    return sum(days_in_month[:month - 1]) + day

with open("input10.txt", "r") as infile:
    lines = [line.strip() for line in infile if line.strip()]

current_day = to_day_of_year(lines[0])
n = int(lines[1])

result = []
for i in range(2, 2 + n):
    cell, drop_date = lines[i].split()
    if current_day - to_day_of_year(drop_date) > 3:
        result.append(cell)

with open("output10.txt", "w") as outfile:
    outfile.write("\n".join(result))

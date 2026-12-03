with open("input8.txt", "r") as infile:
    steps = [int(line.strip()) for line in infile if line.strip()]

if len(steps) == 366:
    days_in_month = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
else:
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

averages = []
start = 0
for days in days_in_month:
    month_steps = steps[start : start + days]
    avg = sum(month_steps) / days
    averages.append(str(avg))
    start += days

with open("output8.txt", "w") as outfile:
    outfile.write("\n".join(averages))

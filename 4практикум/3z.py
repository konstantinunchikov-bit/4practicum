with open("input3.txt", "r") as infile:
    lines = infile.readlines()

result = ""
for line in lines:
    if line.strip():  # проверяем, что строка не пустая
        result += line[0]

with open("output3.txt", "w") as outfile:
    outfile.write(result)

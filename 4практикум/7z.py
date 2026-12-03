with open("input7.txt", "r") as infile:
    lines = infile.readlines()

with open("input7.txt", "w") as outfile:
    for line in lines:
        if line.strip() != "100":
            outfile.write(line)

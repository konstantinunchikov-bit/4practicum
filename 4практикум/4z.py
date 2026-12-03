with open("input4.txt", "r") as infile:
    lines = infile.readlines()

with open("output4.txt", "w") as outfile:
    for line in lines:
        if len(line.rstrip("\n")) > 20:
            outfile.write(line)
